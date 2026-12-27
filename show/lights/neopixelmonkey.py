
import neopixel
import board


class NeoPixel(neopixel.NeoPixel):

    def __init__(self, conf, *args, **kwargs):

        # Minimum output brightness (0-255)
        self.min_visible_pwm = 4

        # Remember the RGB positions in the GRB buffer
        self._channel_positions = (
            neopixel.GRB.index("R"),
            neopixel.GRB.index("G"),
            neopixel.GRB.index("B")
        )

        super().__init__(
            board.D18,
            int(conf.count),
            bpp=3,
            auto_write=False,

            # Keep your configured global brightness
            brightness=float(conf.brightness),

            pixel_order=neopixel.GRB
        )

    # -------------------------------------------------
    # Compatible with your existing patterns
    # -------------------------------------------------

    def setPixelColor(self, n, color):
        self[n] = color

    def setAll(self, color):
        self.fill(color)

    def getPixelColor(self, n):
        return self[n]

    # -------------------------------------------------
    # Brightness correction at final LED output
    # -------------------------------------------------

    def _transmit(self, buffer):

        brightness = self.brightness
        min_pwm = max(0, min(255, int(self.min_visible_pwm)))

        # Brightness zero means everything stays off
        if brightness <= 0 or min_pwm <= 0:
            return super()._transmit(buffer)

        # Original pixel values BEFORE global brightness.
        # This is important for fading effects.
        raw = getattr(self, "_pre_brightness_buffer", None)

        if raw is None:
            raw = buffer

        # Never modify Adafruit's internal buffers
        output = bytearray(buffer)

        r_pos, g_pos, b_pos = self._channel_positions

        for i in range(len(self)):

            base = i * 3

            positions = (
                base + r_pos,
                base + g_pos,
                base + b_pos
            )

            # Read original RGB values
            original = [raw[p] for p in positions]

            # Preserve completely black pixels
            if max(original) == 0:
                continue

            # Apply global brightness
            scaled = [c * brightness for c in original]

            peak = max(scaled)

            # Raise dim pixels to minimum visible brightness
            if 0 < peak < min_pwm:

                factor = min_pwm / peak

                scaled = [
                    c * factor for c in scaled
                ]

            # Write corrected RGB values
            for pos, value in zip(positions, scaled):

                output[pos] = max(
                    0,
                    min(255, int(value + 0.5))
                )

        # Send corrected data to the actual LEDs
        return super()._transmit(output)
