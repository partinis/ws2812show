"""Living Chaos Beams: a continuously mutating ColorBeams2-style animation.

This remains a beam-and-trail effect throughout its run. Many independent,
brightly colored beams travel in changing directions and speeds, overlap,
mutate their tails, drift through new hues, split into spectral streaks, and
spawn new companions. It does not switch into unrelated visual effect genres.
"""
from .pattern import Pattern
import colorsys
import math
import random
import time


def _clamp(value, low=0.0, high=255.0):
    return max(low, min(high, value))


def _rgb(r, g, b):
    return (int(_clamp(r)), int(_clamp(g)), int(_clamp(b)))


def _hsv(hue, saturation=1.0, value=1.0):
    r, g, b = colorsys.hsv_to_rgb(hue % 1.0,
                                  _clamp(saturation, 0.0, 1.0),
                                  _clamp(value, 0.0, 1.0))
    return (r, g, b)


def _add_pixel(canvas, index, color, amount=1.0):
    """Add normalized RGB light to a pixel, clipping only at final render."""
    if 0 <= index < len(canvas):
        pixel = canvas[index]
        pixel[0] = min(3.0, pixel[0] + color[0] * amount)
        pixel[1] = min(3.0, pixel[1] + color[1] * amount)
        pixel[2] = min(3.0, pixel[2] + color[2] * amount)


def _new_beam(rng, n, force=False):
    """Build one independently randomized moving light beam."""
    direction = rng.choice((-1.0, 1.0))
    speed = rng.uniform(0.35, 2.8)
    if rng.random() < 0.12:
        speed = rng.uniform(2.8, 4.8)
    tail = rng.randint(max(3, min(8, n)), max(4, min(max(8, n // 2), 80))) if n > 4 else rng.randint(2, 5)
    return {
        'pos': rng.uniform(0, max(0, n - 1)),
        'direction': direction,
        'speed': speed,
        'hue': rng.random(),
        'hue_drift': rng.uniform(-0.0045, 0.0045),
        'tail': tail,
        'power': rng.uniform(0.62, 1.0),
        'width': rng.choice((0, 0, 1, 1, 2, 3)),
        'curve': rng.uniform(0.75, 2.8),
        'style': rng.randrange(6),
        'phase': rng.uniform(0, math.tau),
        'pulse_speed': rng.uniform(0.025, 0.14),
        'age': 0,
        'life': rng.randint(90, 420),
        'bounce': rng.random() < 0.22,
        'wobble': rng.uniform(0.0, 0.18),
        'spectral_span': rng.uniform(0.04, 0.28),
        'mutation': rng.randint(18, 75),
        'spawned': False,
    }


def _mutate_beam(beam, rng, n):
    """Change beam characteristics without replacing the beam-show aesthetic."""
    beam['hue'] = (beam['hue'] + rng.uniform(-0.22, 0.22)) % 1.0
    beam['hue_drift'] = max(-0.009, min(0.009,
                            beam['hue_drift'] + rng.uniform(-0.003, 0.003)))
    beam['tail'] = max(3, min(max(4, n), int(beam['tail'] * rng.uniform(0.62, 1.48))))
    beam['width'] = rng.choice((0, 0, 1, 1, 2, 3, 4))
    beam['curve'] = rng.uniform(0.65, 3.2)
    beam['style'] = rng.randrange(6)
    beam['power'] = max(0.5, min(1.0, beam['power'] + rng.uniform(-0.2, 0.2)))
    beam['speed'] = max(0.25, min(5.0, beam['speed'] * rng.uniform(0.62, 1.52)))
    if rng.random() < 0.34:
        beam['direction'] *= -1.0
    beam['pulse_speed'] = rng.uniform(0.025, 0.16)
    beam['spectral_span'] = rng.uniform(0.03, 0.34)
    beam['mutation'] = rng.randint(15, 80)


def _draw_beam(canvas, beam, tick, rng, global_hue):
    n = len(canvas)
    if n <= 0:
        return
    head = int(round(beam['pos']))
    direction = 1 if beam['direction'] >= 0 else -1
    tail = max(2, min(beam['tail'], max(2, n)))
    width = beam['width']
    pulse = 0.72 + 0.28 * math.sin(beam['phase'])
    head_hue = (beam['hue'] + global_hue) % 1.0

    for distance in range(tail + 1):
        # Trail intensity falls away from the head with a changing decay curve.
        ratio = distance / float(max(1, tail))
        if beam['style'] == 0:
            intensity = math.exp(-((ratio ** beam['curve']) * 3.2))
        elif beam['style'] == 1:
            intensity = (1.0 - ratio) ** beam['curve']
        elif beam['style'] == 2:
            intensity = math.exp(-ratio * 2.2) * (0.72 + 0.28 * math.sin(distance * 0.48 + beam['phase']))
        elif beam['style'] == 3:
            band = 0.48 + 0.52 * (0.5 + 0.5 * math.sin(distance * 0.42 - beam['phase']))
            intensity = math.exp(-ratio * 2.6) * band
        elif beam['style'] == 4:
            intensity = max(0.0, 1.0 - ratio) ** 1.25
            if distance % max(2, int(tail / 5)) == 0:
                intensity *= 1.22
        else:
            intensity = math.exp(-((ratio ** 1.6) * 2.5)) * (0.58 + 0.42 * math.sin(beam['phase'] * 0.7 + distance * 0.18) ** 2)

        intensity = max(0.0, intensity * beam['power'] * pulse)
        pixel_pos = head - direction * distance
        # All beam types keep a bright leading core, like ColorBeams2.
        if distance == 0:
            intensity = min(1.35, intensity * 1.35)

        if beam['bounce']:
            if n == 1:
                center = 0
            else:
                center = pixel_pos % (2 * (n - 1))
                if center > n - 1:
                    center = 2 * (n - 1) - center
        else:
            center = pixel_pos % n

        # Spectral tails shift hue along the streak; other styles keep a solid beam.
        if beam['style'] == 2 or beam['style'] == 5:
            hue = head_hue + beam['spectral_span'] * ratio
        elif beam['style'] == 3:
            hue = head_hue + (0.035 if (distance // max(1, tail // 6)) % 2 else -0.035)
        else:
            hue = head_hue + beam['spectral_span'] * ratio * 0.18
        saturation = 0.92 if distance else 0.58
        color = _hsv(hue, saturation, 1.0)

        # Small side-glow around the beam axis makes wide beams feel luminous.
        for side in range(-width, width + 1):
            spread = math.exp(-(side * side) / max(1.0, (width + 0.65) ** 2))
            idx = int(center) + side
            if beam['bounce']:
                if n == 1:
                    idx = 0
                else:
                    idx %= 2 * (n - 1)
                    if idx > n - 1:
                        idx = 2 * (n - 1) - idx
            else:
                idx %= n
            _add_pixel(canvas, idx, color, intensity * spread)

    # Occasional tiny white-hot glint at the beam's nose.
    if rng.random() < 0.18:
        core = int(round(beam['pos']))
        if beam['bounce'] and n > 1:
            core %= 2 * (n - 1)
            if core > n - 1:
                core = 2 * (n - 1) - core
        else:
            core %= n
        _add_pixel(canvas, core, (1.0, 0.96, 0.82), rng.uniform(0.15, 0.55))


class LivingChaos(Pattern):
    """Endlessly mutating ColorBeams2-style beams with fresh random behavior."""

    @classmethod
    def get_id(cls):
        # Keep the existing Living Chaos ID so this replaces the previous module.
        return 209

    @classmethod
    def update(cls, strip, state):
        n = len(strip)
        if n <= 0:
            return

        # A fresh system-seeded RNG gives every activation a new starting universe.
        rng = random.Random()
        try:
            frames = int(getattr(state, 'living_chaos_beams_frames',
                                 getattr(state, 'living_chaos_frames', 1800)))
        except Exception:
            frames = 1800
        try:
            delay = float(getattr(state, 'living_chaos_beams_delay',
                                  getattr(state, 'living_chaos_delay', 0.022)))
        except Exception:
            delay = 0.022
        delay = max(0.004, min(0.15, delay))

        # Several beams are visible immediately, with a changing target population.
        beams = [_new_beam(rng, n) for _ in range(rng.randint(4, 9))]
        target_count = rng.randint(5, 12)
        canvas = [[0.0, 0.0, 0.0] for _ in range(n)]
        global_hue = rng.random()
        hue_drift = rng.uniform(-0.0015, 0.0015)
        frame_no = 0
        population_timer = rng.randint(12, 45)
        palette_timer = rng.randint(20, 85)
        flash = 0.0

        while frames <= 0 or frame_no < frames:
            # Residual trails fade organically rather than being cleared each frame.
            fade = rng.uniform(0.78, 0.91)
            if rng.random() < 0.018:
                fade = rng.uniform(0.58, 0.74)  # sudden ghost-trail wipe
            for pixel in canvas:
                pixel[0] *= fade
                pixel[1] *= fade
                pixel[2] *= fade

            global_hue = (global_hue + hue_drift + rng.uniform(-0.0012, 0.0012)) % 1.0
            if rng.random() < 0.018:
                hue_drift = rng.uniform(-0.004, 0.004)
            if rng.random() < 0.012:
                flash = rng.uniform(0.35, 0.9)
            else:
                flash *= rng.uniform(0.48, 0.78)

            population_timer -= 1
            if population_timer <= 0:
                target_count = max(2, min(18, target_count + rng.choice((-4, -3, -2, -1, 1, 2, 3, 4))))
                population_timer = rng.randint(10, 55)

            # Spawn beams continually; each receives new direction, speed, hue and tail.
            while len(beams) < target_count:
                new_beam = _new_beam(rng, n)
                if rng.random() < 0.5:
                    new_beam['pos'] = 0 if new_beam['direction'] > 0 else max(0, n - 1)
                beams.append(new_beam)

            palette_timer -= 1
            if palette_timer <= 0:
                global_hue = (global_hue + rng.uniform(-0.42, 0.42)) % 1.0
                palette_timer = rng.randint(18, 95)
                # Mutate several beams together, but retain independent beam motion.
                for beam in beams:
                    if rng.random() < 0.38:
                        beam['hue'] = (beam['hue'] + rng.uniform(-0.3, 0.3)) % 1.0

            for beam in beams:
                beam['age'] += 1
                beam['phase'] += beam['pulse_speed']
                beam['hue'] = (beam['hue'] + beam['hue_drift'] + rng.uniform(-0.001, 0.001)) % 1.0
                beam['pos'] += beam['direction'] * beam['speed']

                # Small speed fluctuations and occasional sharp directional changes.
                if rng.random() < 0.055:
                    beam['speed'] = max(0.22, min(5.0, beam['speed'] + rng.uniform(-0.65, 0.65)))
                if rng.random() < 0.012:
                    beam['direction'] *= -1.0
                if rng.random() < 0.035:
                    beam['hue_drift'] = max(-0.009, min(0.009, beam['hue_drift'] + rng.uniform(-0.003, 0.003)))
                if rng.random() < 0.022:
                    beam['wobble'] = rng.uniform(0.0, 0.3)
                beam['pos'] += math.sin(beam['phase'] * 0.7) * beam['wobble']

                beam['mutation'] -= 1
                if beam['mutation'] <= 0:
                    _mutate_beam(beam, rng, n)

                _draw_beam(canvas, beam, frame_no, rng, global_hue)

                # A rare beam spawns a short-lived, differently colored companion.
                if rng.random() < 0.0035 and len(beams) < 20:
                    child = _new_beam(rng, n)
                    child['pos'] = beam['pos']
                    child['direction'] = -beam['direction'] if rng.random() < 0.5 else beam['direction']
                    child['hue'] = (beam['hue'] + rng.uniform(0.18, 0.58)) % 1.0
                    child['tail'] = max(3, int(beam['tail'] * rng.uniform(0.4, 0.9)))
                    child['life'] = rng.randint(35, 110)
                    beams.append(child)

            # Retire expired or out-of-range bouncing beams; looping beams are recycled.
            survivors = []
            for beam in beams:
                expired = beam['age'] >= beam['life']
                off_edge = beam['bounce'] and (beam['pos'] < -beam['tail'] or beam['pos'] > n - 1 + beam['tail'])
                if expired or off_edge:
                    if rng.random() < 0.68:
                        replacement = _new_beam(rng, n)
                        replacement['pos'] = (0 if replacement['direction'] > 0 else n - 1) if n > 1 else 0
                        survivors.append(replacement)
                else:
                    if not beam['bounce']:
                        beam['pos'] %= n
                    survivors.append(beam)
            beams = survivors

            # Render additive overlapping beams and their afterglow.
            master_brightness = rng.uniform(0.84, 1.0)
            for i, pixel in enumerate(canvas):
                shimmer = 0.93 + 0.07 * math.sin(frame_no * 0.071 + i * 0.13)
                r = min(1.0, pixel[0] * master_brightness * shimmer + flash * 0.05)
                g = min(1.0, pixel[1] * master_brightness * shimmer + flash * 0.045)
                b = min(1.0, pixel[2] * master_brightness * shimmer + flash * 0.055)
                # Random micro-glints keep the beam field lively, not noisy everywhere.
                if rng.random() < 0.0018:
                    r, g, b = 1.0, 1.0, rng.uniform(0.72, 1.0)
                color = _rgb(r * 255, g * 255, b * 255)
                try:
                    strip[i] = color
                except Exception:
                    setter = getattr(strip, 'setPixelColor', None)
                    if callable(setter):
                        setter(i, (color[0] << 16) | (color[1] << 8) | color[2])

            show = getattr(strip, 'show', None)
            if callable(show):
                show()
            time.sleep(delay)
            frame_no += 1
