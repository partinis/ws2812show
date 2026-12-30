"""Living Chaos: a continuously evolving, practically non-repeating LED universe.

The pattern changes its own animation engines, rules, palettes, directions, speeds,
particle populations and transition timing while it runs. It is intentionally not
one fixed animation sequence.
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


def _hsv(h, s, v):
    r, g, b = colorsys.hsv_to_rgb(h % 1.0, _clamp(s, 0.0, 1.0), _clamp(v, 0.0, 1.0))
    return _rgb(r * 255, g * 255, b * 255)


def _write_pixel(strip, index, color):
    """Use tuple indexing like the supplied patterns; support packed RGB fallback."""
    color = _rgb(*color)
    try:
        strip[index] = color
        return
    except Exception:
        pass
    setter = getattr(strip, 'setPixelColor', None)
    if callable(setter):
        setter(index, (color[0] << 16) | (color[1] << 8) | color[2])


def _new_engine(rng, n, kind=None):
    kinds = ('waves', 'swarm', 'cells', 'reaction', 'chaos', 'fronts', 'noise', 'orbit', 'sparks')
    kind = kind or rng.choice(kinds)
    engine = {
        'kind': kind,
        'hue': rng.random(),
        'phase': rng.uniform(0.0, math.tau),
        'speed': rng.uniform(-0.19, 0.19),
        'field': [0.0] * n,
    }
    if kind == 'waves':
        engine['waves'] = [
            (rng.uniform(1.0, 15.0), rng.uniform(-0.24, 0.24), rng.uniform(0, math.tau), rng.uniform(0.2, 1.0))
            for _ in range(rng.randint(3, 8))
        ]
        engine['warp'] = rng.uniform(0.2, 3.2)
    elif kind == 'swarm':
        engine['particles'] = [
            [rng.uniform(0, max(0, n - 1)), rng.uniform(-1.5, 1.5), rng.uniform(0.4, 1.0), rng.randint(8, 28)]
            for _ in range(max(4, min(24, n // 9)))
        ]
    elif kind == 'cells':
        engine['cells'] = [rng.random() < 0.28 for _ in range(n)]
        engine['rule'] = rng.randrange(256)
        engine['rule_age'] = 0
        engine['rule_span'] = rng.randint(12, 45)
    elif kind == 'reaction':
        engine['a'] = [1.0] * n
        engine['b'] = [0.0] * n
        for _ in range(max(2, n // 18)):
            p = rng.randrange(n)
            engine['b'][p] = rng.uniform(0.35, 0.95)
        engine['feed'] = rng.uniform(0.025, 0.058)
        engine['kill'] = rng.uniform(0.045, 0.068)
        engine['diff_a'] = rng.uniform(0.65, 1.0)
        engine['diff_b'] = rng.uniform(0.28, 0.55)
    elif kind == 'chaos':
        engine['chaos'] = [rng.uniform(0.05, 0.95) for _ in range(n)]
        engine['r'] = rng.uniform(3.72, 3.99)
        engine['coupling'] = rng.uniform(0.0, 0.12)
    elif kind == 'fronts':
        engine['fronts'] = []
    elif kind == 'noise':
        engine['anchors'] = [rng.random() for _ in range(max(3, min(18, n // 3 + 2)))]
        engine['noise_tick'] = 0
        engine['noise_span'] = rng.randint(2, 7)
    elif kind == 'orbit':
        engine['orbs'] = [
            [rng.uniform(0, max(0, n - 1)), rng.uniform(-1.1, 1.1), rng.uniform(1.0, max(2.0, n * 0.13)), rng.uniform(0.45, 1.0)]
            for _ in range(rng.randint(2, 6))
        ]
    elif kind == 'sparks':
        engine['sparks'] = []
    return engine


def _step_engine(engine, n, tick, rng):
    kind = engine['kind']
    field = engine['field']
    phase = engine['phase']
    engine['phase'] += engine['speed']

    if kind == 'waves':
        waves = engine['waves']
        for i in range(n):
            x = i / max(1, n)
            total = 0.0
            weight = 0.0
            for freq, speed, offset, amp in waves:
                warped = x * freq + phase * speed * 7.0 + offset
                warped += engine['warp'] * math.sin(x * (freq * 0.31 + 1.0) - phase * 0.7)
                total += math.sin(warped) * amp
                weight += amp
            field[i] = 0.5 + 0.5 * math.tanh((total / max(0.01, weight)) * 1.55)

    elif kind == 'swarm':
        for i in range(n):
            field[i] *= 0.79
        particles = engine['particles']
        if rng.random() < 0.58 and n:
            particles.append([rng.uniform(0, n - 1), rng.uniform(-2.2, 2.2), rng.uniform(0.5, 1.0), rng.randint(8, 32)])
        for p in particles:
            p[1] += rng.uniform(-0.28, 0.28)
            p[1] = max(-2.8, min(2.8, p[1]))
            p[0] = (p[0] + p[1]) % n
            p[3] -= 1
            center = int(p[0])
            radius = rng.randint(1, 4)
            for d in range(-radius, radius + 1):
                index = (center + d) % n
                contribution = p[2] * math.exp(-(d * d) / max(1.0, radius * radius * 0.55))
                field[index] = max(field[index], contribution)
        engine['particles'] = [p for p in particles if p[3] > 0]

    elif kind == 'cells':
        cells = engine['cells']
        engine['rule_age'] += 1
        if engine['rule_age'] >= engine['rule_span']:
            engine['rule'] = rng.randrange(256)
            engine['rule_age'] = 0
            engine['rule_span'] = rng.randint(8, 42)
            # Occasionally disturb the living field so it never settles into one loop.
            for _ in range(max(1, n // 25)):
                cells[rng.randrange(n)] = bool(rng.getrandbits(1))
        nxt = [False] * n
        rule = engine['rule']
        for i in range(n):
            left, mid, right = cells[(i - 1) % n], cells[i], cells[(i + 1) % n]
            neighborhood = (int(left) << 2) | (int(mid) << 1) | int(right)
            nxt[i] = bool((rule >> neighborhood) & 1)
            field[i] = 1.0 if mid else 0.0
        engine['cells'] = nxt

    elif kind == 'reaction':
        a, b = engine['a'], engine['b']
        na, nb = [0.0] * n, [0.0] * n
        feed, kill = engine['feed'], engine['kill']
        da, db = engine['diff_a'], engine['diff_b']
        for i in range(n):
            left, right = (i - 1) % n, (i + 1) % n
            lap_a = a[left] + a[right] - 2.0 * a[i]
            lap_b = b[left] + b[right] - 2.0 * b[i]
            reaction = a[i] * b[i] * b[i]
            na[i] = max(0.0, min(1.0, a[i] + da * lap_a - reaction + feed * (1.0 - a[i])))
            nb[i] = max(0.0, min(1.0, b[i] + db * lap_b + reaction - (kill + feed) * b[i]))
            field[i] = nb[i]
        engine['a'], engine['b'] = na, nb
        if rng.random() < 0.06 and n:
            p = rng.randrange(n)
            engine['b'][p] = min(1.0, engine['b'][p] + rng.uniform(0.15, 0.55))

    elif kind == 'chaos':
        values = engine['chaos']
        coupling = engine['coupling']
        r = engine['r'] + rng.uniform(-0.012, 0.012)
        for i in range(n):
            neighbors = (values[(i - 1) % n] + values[(i + 1) % n]) * 0.5
            x = values[i]
            local = r * x * (1.0 - x)
            values[i] = max(0.0, min(1.0, local + coupling * (neighbors - x) + rng.uniform(-0.008, 0.008)))
            field[i] = values[i]
        engine['r'] = max(3.65, min(3.999, r))

    elif kind == 'fronts':
        fronts = engine['fronts']
        if rng.random() < 0.22:
            fronts.append([rng.uniform(-n * 0.2, n * 1.2), rng.choice((-1, 1)) * rng.uniform(0.35, 2.8), rng.uniform(2.0, max(3.0, n * 0.12)), rng.uniform(0.45, 1.0)])
        for i in range(n):
            field[i] = 0.015
        for front in fronts:
            front[0] += front[1]
            front[3] *= rng.uniform(0.985, 0.998)
            for i in range(n):
                d = abs(i - front[0])
                # A bright front with a broad, softer wake.
                value = front[3] * (0.72 * math.exp(-((d / max(1.0, front[2] * 0.28)) ** 2)) + 0.28 * math.exp(-d / max(1.0, front[2])))
                field[i] = max(field[i], value)
        engine['fronts'] = [f for f in fronts if 0 <= f[0] <= n - 1 and f[3] > 0.035]

    elif kind == 'noise':
        engine['noise_tick'] += 1
        if engine['noise_tick'] >= engine['noise_span']:
            engine['noise_tick'] = 0
            old = engine['anchors']
            engine['anchors'] = [max(0.0, min(1.0, old[i] * rng.uniform(0.3, 0.8) + rng.random() * rng.uniform(0.2, 0.8))) for i in range(len(old))]
        anchors = engine['anchors']
        for i in range(n):
            pos = i * (len(anchors) - 1) / max(1, n - 1)
            left = int(pos)
            frac = pos - left
            smooth = frac * frac * (3.0 - 2.0 * frac)
            field[i] = anchors[left] * (1.0 - smooth) + anchors[min(left + 1, len(anchors) - 1)] * smooth

    elif kind == 'orbit':
        for i in range(n):
            field[i] = 0.01
        for orb in engine['orbs']:
            orb[0] = (orb[0] + orb[1]) % n
            orb[1] += rng.uniform(-0.11, 0.11)
            orb[1] = max(-1.6, min(1.6, orb[1]))
            orb[3] = max(0.35, min(1.0, orb[3] + rng.uniform(-0.025, 0.025)))
            for i in range(n):
                d = min(abs(i - orb[0]), n - abs(i - orb[0]))
                field[i] = max(field[i], orb[3] * math.exp(-(d * d) / max(1.0, orb[2] * orb[2])))

    elif kind == 'sparks':
        for i in range(n):
            field[i] *= 0.68
        sparks = engine['sparks']
        for _ in range(rng.randint(1, max(2, n // 18 + 1))):
            if n:
                p = rng.randrange(n)
                field[p] = max(field[p], rng.uniform(0.45, 1.0))
        # Random local energy exchange makes each spark field mutate over time.
        for i in range(n):
            if rng.random() < 0.035:
                field[i] = min(1.0, field[i] + rng.uniform(0.2, 0.7))
        engine['sparks'] = sparks

    return [max(0.0, min(1.0, v)) for v in field]


class LivingChaos(Pattern):
    """Meta-pattern that invents and mutates new visual behavior while running."""

    @classmethod
    def get_id(cls):
        return 208

    @classmethod
    def update(cls, strip, state):
        n = len(strip)
        if n <= 0:
            return

        # A fresh system-seeded RNG makes every activation start from new conditions.
        rng = random.Random()
        try:
            max_frames = int(getattr(state, 'living_chaos_frames', 1800))
        except Exception:
            max_frames = 1800
        try:
            delay = float(getattr(state, 'living_chaos_delay', 0.025))
        except Exception:
            delay = 0.025
        delay = max(0.005, min(0.15, delay))
        # Set living_chaos_frames = 0 for an endless run (only if your app can stop
        # the pattern from another thread when the user selects a different effect).

        kinds = ('waves', 'swarm', 'cells', 'reaction', 'chaos', 'fronts', 'noise', 'orbit', 'sparks')
        primary = _new_engine(rng, n)
        secondary = _new_engine(rng, n, rng.choice(kinds))
        scene_left = rng.randint(35, 105)
        previous = [0.0] * n
        transition_from = [0.0] * n
        transition_left = 0
        transition_total = 1
        hue_base = rng.random()
        hue_velocity = rng.uniform(-0.006, 0.006)
        palette_mode = rng.randrange(5)
        brightness = rng.uniform(0.68, 1.0)
        brightness_target = brightness
        flash = 0.0
        tick = 0

        while max_frames <= 0 or tick < max_frames:
            if scene_left <= 0:
                transition_from = previous[:]
                primary = secondary
                secondary = _new_engine(rng, n, rng.choice(kinds))
                if rng.random() < 0.72:
                    primary = _new_engine(rng, n, rng.choice(kinds))
                scene_left = rng.randint(28, 115)
                transition_total = rng.randint(8, 30)
                transition_left = transition_total
                hue_base = (hue_base + rng.uniform(-0.48, 0.48)) % 1.0
                hue_velocity = rng.uniform(-0.009, 0.009)
                palette_mode = rng.randrange(7)
                brightness_target = rng.uniform(0.48, 1.0)

            field_a = _step_engine(primary, n, tick, rng)
            field_b = _step_engine(secondary, n, tick, rng)
            mix = 0.15 + 0.7 * (0.5 + 0.5 * math.sin(tick * rng.uniform(0.0007, 0.0015) + primary['phase']))
            raw = [max(0.0, min(1.0, field_a[i] * (1.0 - mix) + field_b[i] * mix)) for i in range(n)]

            if transition_left > 0:
                alpha = 1.0 - transition_left / float(transition_total)
                raw = [transition_from[i] * (1.0 - alpha) + raw[i] * alpha for i in range(n)]
                transition_left -= 1

            # Random, slow palette mutation plus occasional short-lived energy surges.
            hue_base = (hue_base + hue_velocity + rng.uniform(-0.0015, 0.0015)) % 1.0
            brightness += (brightness_target - brightness) * 0.018
            if rng.random() < 0.012:
                brightness_target = rng.uniform(0.45, 1.0)
            if rng.random() < 0.018:
                flash = rng.uniform(0.35, 0.95)
            else:
                flash *= rng.uniform(0.52, 0.82)

            for i, value in enumerate(raw):
                x = i / max(1, n - 1)
                if palette_mode == 0:
                    hue = hue_base + value * 0.24 + x * 0.16
                elif palette_mode == 1:
                    hue = hue_base + math.sin(x * math.tau + tick * 0.013) * 0.14 + value * 0.12
                elif palette_mode == 2:
                    hue = hue_base + value * 0.48
                elif palette_mode == 3:
                    hue = hue_base + x * 0.42 + math.sin(tick * 0.01 + value * 4.0) * 0.08
                elif palette_mode == 4:
                    hue = hue_base + math.sin(value * 8.0 + x * 5.0) * 0.22
                elif palette_mode == 5:
                    hue = hue_base + (0.5 if value > 0.5 else -0.12) + x * 0.08
                else:
                    hue = hue_base + value * 0.31 + math.sin(x * 13.0 - tick * 0.027) * 0.07

                sat = 0.62 + 0.34 * abs(math.sin(hue * math.tau + tick * 0.003))
                level = (0.025 + 0.975 * (value ** rng.uniform(0.48, 0.82))) * brightness
                level = min(1.0, level + flash * (0.15 + 0.35 * value))
                color = _hsv(hue, sat, level)

                # Independent pixel-scale mutations create fine detail and prevent
                # the global animation from becoming a predictable loop.
                if rng.random() < 0.012:
                    color = _rgb(255, 255, rng.randint(180, 255))
                elif rng.random() < 0.008:
                    color = _hsv(rng.random(), rng.uniform(0.55, 1.0), rng.uniform(0.35, 1.0))
                _write_pixel(strip, i, color)

            previous = raw
            show = getattr(strip, 'show', None)
            if callable(show):
                show()
            time.sleep(delay)
            scene_left -= 1
            tick += 1
