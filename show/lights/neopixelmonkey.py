"""NeoPixel wrapper with master/max brightness and temporal dimming.

Designed for Raspberry Pi + Adafruit CircuitPython NeoPixel (Blinka).

Compatible with the project's existing calls:
    strip[index] = (r, g, b)
    strip.setPixelColor(index, (r, g, b))
    strip.setAll((r, g, b))
    strip.fill((r, g, b))
    strip.getPixelColor(index)
    strip.show()

The Adafruit PixelBuf brightness remains at 1.0. Master brightness is applied
in _transmit(), where per-channel fractional error is carried between frames.
That temporal dithering makes the *average* output dimmer than PWM 1.

IMPORTANT:
- Set min_visible_pwm=0 to allow output below PWM 1. A positive minimum
  intentionally raises dim pixels and therefore defeats sub-PWM dimming.
- Dithering can flicker at extremely low levels. The optional refresh thread
  repeatedly transmits the last shown frame at refresh_hz, independent of how
  often an animation calls show(). This improves consistency but cannot make
  arbitrarily low averages perfectly flicker-free.
"""

from __future__ import annotations

import math
import threading
import time

import board
import neopixel as adafruit_neopixel


class NeoPixel(adafruit_neopixel.NeoPixel):
    """Adafruit NeoPixel subclass with temporal dimming below PWM 1.

    Args:
        conf: Existing project config object. Uses conf.count and
            conf.brightness (0.0..1.0). Optional conf.min_visible_pwm and
            conf.max_visible_pwm are also honored.
        pin: GPIO pin. Defaults to board.D18.
        min_visible_pwm: Optional minimum peak PWM for lit pixels, 0..255.
            IMPORTANT: use 0 for sub-PWM-1 dimming. Default: 0.
        max_visible_pwm: Maximum peak channel value after master brightness,
            0..255. Defaults to conf.max_visible_pwm, otherwise 10 to preserve
            the previous wrapper's default.
        pixel_order: Adafruit byte order. Defaults to neopixel.GRB.
        auto_write: Passed to Adafruit. Defaults to False.
        refresh_hz: Re-transmit the most recently shown frame at this rate.
            Set to 0 to disable the background refresher. Default: 60 Hz.
        dither: Enable per-channel temporal error accumulation. Default True.

    Master brightness is exposed as both strip.brightness and
    strip.master_brightness, in the range 0.0..1.0.
    """

    def __init__(
        self,
        conf,
        *args,
        pin=None,
        min_visible_pwm=None,
        max_visible_pwm=None,
        pixel_order=None,
        auto_write=False,
        refresh_hz=60.0,
        dither=True,
        **kwargs,
    ):
        self._ready = False

        if pin is None:
            pin = board.D18
        if pixel_order is None:
            pixel_order = adafruit_neopixel.GRB

        bpp = int(kwargs.pop("bpp", 3))
        if bpp != 3:
            raise ValueError("This NeoPixel wrapper supports RGB strips only (bpp=3).")
        if args:
            raise TypeError("Unexpected positional arguments after conf; use keyword arguments.")
        if kwargs:
            unexpected = ", ".join(sorted(kwargs))
            raise TypeError("Unexpected NeoPixel options: " + unexpected)

        configured_brightness = self._clamp_float(
            getattr(conf, "brightness", 1.0), 0.0, 1.0, "brightness"
        )

        # A non-zero floor makes dim pixels brighter. Zero is required for
        # sub-PWM-1 temporal dimming. Honor an explicitly configured value.
        if min_visible_pwm is None:
            min_visible_pwm = getattr(conf, "min_visible_pwm", 0)
        if max_visible_pwm is None:
            max_visible_pwm = getattr(conf, "max_visible_pwm", 10)

        self.min_visible_pwm = self._clamp_pwm(min_visible_pwm)
        self.max_visible_pwm = self._clamp_pwm(max_visible_pwm)
        if self.max_visible_pwm < self.min_visible_pwm:
            raise ValueError("max_visible_pwm must be >= min_visible_pwm")

        self.dither = bool(dither)
        self.refresh_hz = self._clamp_float(refresh_hz, 0.0, 240.0, "refresh_hz")

        # PixelBuf's own brightness stays at 1.0. This preserves the raw
        # 8-bit values so fractional scaling happens before integer rounding.
        super().__init__(
            pin,
            int(conf.count),
            bpp=3,
            brightness=1.0,
            auto_write=bool(auto_write),
            pixel_order=pixel_order,
        )

        self._master_brightness = configured_brightness
        self._dither_error = [0.0] * (len(self) * 3)
        self._frame_lock = threading.Lock()
        self._latched_frame = bytes(self._post_brightness_buffer)
        self._stop_refresh = threading.Event()
        self._refresh_thread = None
        self._ready = True

        if self.refresh_hz > 0:
            self._refresh_thread = threading.Thread(
                target=self._refresh_loop,
                name="NeoPixelDitherRefresh",
                daemon=True,
            )
            self._refresh_thread.start()
        else:
            # With no worker, show() transmits synchronously.
            self._transmit(self._latched_frame)

    @staticmethod
    def _clamp_pwm(value):
        value = int(value)
        return max(0, min(255, value))

    @staticmethod
    def _clamp_float(value, low, high, name="value"):
        value = float(value)
        if not math.isfinite(value):
            raise ValueError(f"{name} must be a finite number")
        return max(low, min(high, value))

    @property
    def brightness(self):
        """Master brightness, 0.0 (off) to 1.0 (full source level)."""
        return getattr(self, "_master_brightness", 1.0)

    @brightness.setter
    def brightness(self, value):
        self._master_brightness = self._clamp_float(value, 0.0, 1.0, "brightness")
        # Avoid carrying fractional error from the previous brightness level.
        errors = getattr(self, "_dither_error", None)
        if errors is not None:
            for i in range(len(errors)):
                errors[i] = 0.0
        if getattr(self, "_ready", False) and getattr(self, "auto_write", False):
            self.show()

    @property
    def master_brightness(self):
        return self.brightness

    @master_brightness.setter
    def master_brightness(self, value):
        self.brightness = value

    def setBrightness(self, value):
        """rpi_ws281x-compatible setter: floats 0..1 or integers 0..255."""
        value = float(value)
        if value > 1.0:
            value /= 255.0
        self.brightness = value
        if not self.auto_write:
            self.show()

    def setPixelColor(self, n, color):
        self[int(n)] = color

    def setAll(self, color):
        self.fill(color)

    def getPixelColor(self, n):
        return self[int(n)]

    def show(self):
        """Latch the current raw frame; the worker repeatedly transmits it."""
        frame = bytes(self._post_brightness_buffer)
        with self._frame_lock:
            self._latched_frame = frame

        # In synchronous mode, or during shutdown, transmit immediately.
        if self._refresh_thread is None or self._stop_refresh.is_set():
            self._transmit(frame)

    def _refresh_loop(self):
        interval = 1.0 / self.refresh_hz
        next_frame = time.monotonic()
        while not self._stop_refresh.is_set():
            with self._frame_lock:
                frame = self._latched_frame
            self._transmit(frame)

            next_frame += interval
            now = time.monotonic()
            if next_frame <= now:
                # Do not try to "catch up" with a burst after a slow write.
                next_frame = now + interval
            self._stop_refresh.wait(max(0.0, next_frame - now))

    def _transmit(self, buffer):
        """Apply master/max limits and temporal dithering before GPIO output."""
        output = bytearray(buffer)
        master = self.brightness
        min_pwm = self._clamp_pwm(self.min_visible_pwm)
        max_pwm = self._clamp_pwm(self.max_visible_pwm)

        if max_pwm < min_pwm:
            max_pwm = min_pwm

        # Explicit zero master brightness always means completely off.
        if master <= 0.0 or max_pwm <= 0:
            output[:] = b"\x00" * len(output)
            self._dither_error = [0.0] * len(self._dither_error)
            return super()._transmit(output)

        # Use PixelBuf's byte-order metadata and offsets, not assumptions
        # about GRB ordering. The common scaling factor preserves hue.
        offset = getattr(self, "_offset", 0)
        bpp = getattr(self, "_bpp", 3)
        byteorder = getattr(self, "_byteorder", (0, 1, 2))

        for pixel_index in range(len(self)):
            base = offset + pixel_index * bpp
            positions = [base + byteorder[0], base + byteorder[1], base + byteorder[2]]
            raw = [buffer[pos] for pos in positions]

            if max(raw) == 0:
                for pos in positions:
                    output[pos] = 0
                    self._dither_error[pos] = 0.0
                continue

            scaled = [channel * master for channel in raw]
            peak = max(scaled)

            # Apply maximum peak limit proportionally to all channels.
            if peak > max_pwm:
                factor = max_pwm / peak
                scaled = [channel * factor for channel in scaled]
                peak = max_pwm

            # Optional legacy minimum floor. Keep this at zero to obtain
            # average brightness values below PWM 1.
            if 0.0 < peak < min_pwm:
                factor = min_pwm / peak
                scaled = [channel * factor for channel in scaled]

            for pos, target in zip(positions, scaled):
                if target <= 0.0:
                    output[pos] = 0
                    self._dither_error[pos] = 0.0
                    continue

                if not self.dither:
                    value = int(target + 0.5)
                    self._dither_error[pos] = 0.0
                else:
                    # Error diffusion with symmetric rounding. The residual
                    # carries fractional PWM energy into subsequent frames.
                    accumulated = target + self._dither_error[pos]
                    value = int(math.floor(accumulated + 0.5))
                    value = max(0, min(255, value))
                    self._dither_error[pos] = accumulated - value

                output[pos] = value

        return super()._transmit(output)

    def stop_refresh(self):
        """Stop the background refresher without deinitializing the GPIO pin."""
        self._stop_refresh.set()
        thread = self._refresh_thread
        if thread is not None and thread.is_alive():
            thread.join(timeout=2.0)
        self._refresh_thread = None

    def deinit(self):
        """Stop refresh, turn LEDs off, and release the Adafruit pin."""
        self.stop_refresh()
        # NeoPixel.deinit() calls fill(0), show(), then deinitializes the pin.
        return super().deinit()
