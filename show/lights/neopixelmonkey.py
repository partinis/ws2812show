"""NeoPixel wrapper with master, minimum and maximum per-pixel brightness.

Designed for Raspberry Pi + Adafruit CircuitPython NeoPixel (Blinka):

    import board
    import neopixel

The class keeps the familiar interface used by many rpi_ws281x patterns:
    strip[index] = (r, g, b)
    strip.setPixelColor(index, (r, g, b))
    strip.setAll((r, g, b))
    strip.fill((r, g, b))
    strip.getPixelColor(index)
    strip.show()

Brightness processing is done on a copy of the raw pixel buffer immediately
before transmission. Adafruit's internal PixelBuf brightness is held at 1.0
so dim source values are not rounded away before the minimum PWM can be used.

NOTE: _transmit() is the hook provided for PixelBuf subclasses by Adafruit.
"""

from __future__ import annotations

import math

import board
import neopixel as adafruit_neopixel


class NeoPixel(adafruit_neopixel.NeoPixel):
    """Adafruit NeoPixel subclass with a configurable brightness window.

    Args:
        conf: Existing project config object. Uses conf.count and
            conf.brightness. Brightness is a float from 0.0 to 1.0.
        pin: GPIO pin, defaults to board.D18.
        min_visible_pwm: Minimum peak channel value for a non-black pixel
            after master brightness, range 0..255. Default: 4.
        max_visible_pwm: Maximum peak channel value for a pixel after master
            brightness, range 0..255. Default: 40.
        pixel_order: Adafruit channel order, defaults to neopixel.GRB.
        auto_write: Passed to Adafruit. Defaults to False.

    Master brightness remains available as strip.brightness (0.0..1.0).
    It may be changed while running. Call strip.show() after changing it when
    auto_write=False.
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
        **kwargs,
    ):
        # The project has been using GPIO18 and GRB, so retain those defaults.
        if pin is None:
            pin = board.D18
        if pixel_order is None:
            pixel_order = adafruit_neopixel.GRB

        # This wrapper is specifically for RGB (3-byte) strips.
        bpp = int(kwargs.pop("bpp", 3))
        if bpp != 3:
            raise ValueError("NeoPixel brightness wrapper currently supports RGB strips (bpp=3) only")
        if args:
            raise TypeError("Unexpected positional arguments after conf; use keyword arguments")
        if kwargs:
            unexpected = ", ".join(sorted(kwargs))
            raise TypeError("Unexpected NeoPixel options: " + unexpected)

        configured_brightness = self._clamp_float(
            getattr(conf, "brightness", 1.0), 0.0, 1.0
        )

        if min_visible_pwm is None:
            min_visible_pwm = getattr(conf, "min_visible_pwm", 1)
        if max_visible_pwm is None:
            max_visible_pwm = getattr(conf, "max_visible_pwm", 10)

        self.min_visible_pwm = self._clamp_pwm(min_visible_pwm)
        self.max_visible_pwm = self._clamp_pwm(max_visible_pwm)
        if self.max_visible_pwm < self.min_visible_pwm:
            raise ValueError(
                "max_visible_pwm must be greater than or equal to min_visible_pwm"
            )

        # IMPORTANT: Let PixelBuf store full-resolution input values.
        # Master brightness is applied by this class in _transmit().
        super().__init__(
            pin,
            int(conf.count),
            bpp=3,
            brightness=1.0,
            auto_write=bool(auto_write),
            pixel_order=pixel_order,
        )

        # Restore the application's configured brightness after base init.
        self._master_brightness = configured_brightness

    @staticmethod
    def _clamp_pwm(value):
        value = int(value)
        return max(0, min(255, value))

    @staticmethod
    def _clamp_float(value, low, high):
        value = float(value)
        if not math.isfinite(value):
            raise ValueError("Brightness must be a finite number")
        return max(low, min(high, value))

    @property
    def brightness(self):
        """Master brightness, from 0.0 (off) to 1.0 (full source level)."""
        return getattr(self, "_master_brightness", 1.0)

    @brightness.setter
    def brightness(self, value):
        self._master_brightness = self._clamp_float(value, 0.0, 1.0)
        # Match Adafruit behaviour: when auto_write is on, update immediately.
        if getattr(self, "auto_write", False) and hasattr(self, "pin"):
            self.show()

    def setBrightness(self, value):
        """Compatibility helper: accept 0..1 floats or 0..255 integers."""
        value = float(value)
        if value > 1.0:
            value = value / 255.0
        self.brightness = value
        if not self.auto_write:
            self.show()

    def setPixelColor(self, n, color):
        """rpi_ws281x-style alias for normal NeoPixel indexing."""
        self[int(n)] = color

    def setAll(self, color):
        """rpi_ws281x-style alias for fill()."""
        self.fill(color)

    def getPixelColor(self, n):
        """Return the unscaled RGB value stored for one pixel."""
        return self[int(n)]

    def _transmit(self, buffer):
        """Apply master brightness and per-pixel min/max before GPIO output.

        PixelBuf calls this with its raw buffer because the parent driver is
        initialized with brightness=1.0. The input buffer is never modified.
        Scaling all three bytes by one common factor preserves the pixel hue;
        channel order (GRB/RGB) therefore does not matter here.
        """
        output = bytearray(buffer)

        master = getattr(self, "_master_brightness", 1.0)
        min_pwm = self._clamp_pwm(self.min_visible_pwm)
        max_pwm = self._clamp_pwm(self.max_visible_pwm)
        if max_pwm < min_pwm:
            max_pwm = min_pwm

        # Explicit zero master brightness always means all pixels off.
        if master <= 0.0:
            output[:] = b"\x00" * len(output)
            return super()._transmit(output)

        # This class constructs a headerless, trailerless, 3-byte RGB buffer.
        for start in range(0, len(output), 3):
            pixel = output[start:start + 3]
            if len(pixel) != 3:
                # Defensive: should not occur with bpp=3 and no header/trailer.
                continue

            peak = max(pixel)
            if peak == 0:
                # Preserve actual black/off pixels.
                continue

            scaled_peak = peak * master
            target_peak = max(min_pwm, min(max_pwm, scaled_peak))
            factor = target_peak / peak

            output[start] = max(0, min(255, int(pixel[0] * factor + 0.5)))
            output[start + 1] = max(0, min(255, int(pixel[1] * factor + 0.5)))
            output[start + 2] = max(0, min(255, int(pixel[2] * factor + 0.5)))

        return super()._transmit(output)
