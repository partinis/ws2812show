"""
Lights Client

Responsible for setting the pattern of lights from the data file
"""

import neopixelmonkey
import time
import threading
import sys
import random
import inspect
import importlib
from patterns.pattern import Pattern
from config import Config
from state import State
from util import get_random_color

patterns = [
    'patterns.cosmic_ray',
    'patterns.prism_rain',
    'patterns.neon_braid',
    'patterns.glacier_glow',
    'patterns.biolume_drift',
    'patterns.plasma_arc',
    'patterns.energy_orb',
    'patterns.spectral_pendulum',
    'patterns.orbit_pulse',
    'patterns.interference_rings',
    'patterns.fractal_bloom',
    'patterns.pixel_surge',
    'patterns.glitch_cascade',
    'patterns.digital_static',
    'patterns.synthwave_sunset',
    'patterns.lava_fissure',
    'patterns.candlelight',
    'patterns.welding_sparks',
    'patterns.underwater_caustics',
    'patterns.waterfall',
    'patterns.raindrop_run',
    'patterns.thunder_flash',
    'patterns.shooting_stars',
    'patterns.rainbow_pinwheel',
    'patterns.color_mosaic',
    'patterns.striped_refraction',
    'patterns.breathing_gradient',
    'patterns.center_bloom',
    'patterns.edge_bloom',
    'patterns.running_dots',
    'patterns.starlight_twinkle',
    'patterns.spectral_equalizer',
    'patterns.color_morse',
    'patterns.beacon_sweep',
    'patterns.double_helix',
    'patterns.magnetic_field',
    'patterns.ripple_interference',
    'patterns.neon_circuit',
    'patterns.pixel_sort',
    'patterns.phase_shift'
#     'patterns.aurora',
#     'patterns.plasma',
#     'patterns.matrix_rain',
#     'patterns.comet',
#     'patterns.twin_comets',
#     'patterns.bouncing_balls',
#     'patterns.fireflies',
#     'patterns.starfield',
#     'patterns.ocean_tide',
#     'patterns.lava_lamp',
#     'patterns.police_lights',
#     'patterns.emergency_flash',
#     'patterns.theater_marquee',
#     'patterns.rainbow_chase',
#     'patterns.color_wave',
#     'patterns.water_ripple',
#     'patterns.sparkler',
#     'patterns.meteor_shower',
#     'patterns.rocket_burst',
#     'patterns.sunrise',
#     'patterns.sunset_gradient',
#     'patterns.candy_cane',
#     'patterns.heartbeat',
#     'patterns.dual_scanner',
#     'patterns.kaleidoscope',
#     'patterns.lightning_storm',
#     'patterns.nebula',
#     'patterns.ember_glow',
#     'patterns.prism_sweep',
#     'patterns.diamond_dust'
#     # 'patterns.solid',
#     # 'patterns.blink',
#     'patterns.scroll',
#     'patterns.wipeup',
#     # 'patterns.wipedown',
#     'patterns.random',
#     'patterns.larson',
#     # 'patterns.scrollsmooth',
#     # 'patterns.pulse',
#     'patterns.traditional',
#     # 'patterns.colorbeams',
#     'patterns.colorbeams2',
#     'patterns.cylon',
#     'patterns.rainbow',
#     'patterns.meteorrain',
#     'patterns.newkitt',
#     'patterns.filldownrandom',
#     'patterns.randomcolors',
#     'patterns.twinkle',
#     'patterns.scrollrows',
#     'patterns.chaser',
#     'patterns.dashedchaser',
#     'patterns.fire',
#     'patterns.confetti',
#     'patterns.fireworks',
#     'patterns.colorsnow',
#     'patterns.randommove',
#     # 'patterns.test',
]


def update(strip, state, pattern_handlers):
    """
    Updates the neopixel state using the dynamically loaded modules from the list of the patterns
    :param strip:
    :return:
    """
    # update the random colors if used
    if state.random1:
        state.color1 = get_random_color()
    if state.random2:
        state.color2 = get_random_color()
    # run the update method for the pattern handler with the matching pattern id
    if state.pattern in pattern_handlers:
        pattern_handlers[state.pattern].update(strip, state)
    else:
        # if not found, use solid color, which should always be at 0
        pattern_handlers[0].update(strip, state)


if __name__ == '__main__':
    conf = Config()
    state = State()

    # import all the patterns
    pattern_handlers = {}
    for p in patterns:
        # import the module
        mod = importlib.import_module(p)
        # get all of the Pattern subclasses defined inside this module
        for name, obj in inspect.getmembers(mod):
            if obj is not Pattern and isinstance(obj, type) and issubclass(obj, Pattern):
                # append an instance of this class into the handler dict, by the pattern id
                instance = obj()
                pattern_handlers[instance.get_id()] = instance

    # initialize the led strip
    with neopixelmonkey.NeoPixel(conf) as strip:
        state = State()
        # state.pattern = sys.argv[1]
        # state.pattern = int(sys.argv[1])
        pattern_index = 0
        try:
            while True:
                if len(sys.argv) > 1:
                    state.pattern = int(sys.argv[1])
                else:
                    state.pattern = list(pattern_handlers.keys())[pattern_index]
                    pattern_index = (pattern_index + 1) % len(pattern_handlers)
#                     state.pattern = random.choice(list(pattern_handlers.keys()))
                print("Calling function " + str(state.pattern))
                # update the state of the led strip
                try:
                    update(strip, state, pattern_handlers)
                    # write the data to the led strip
                    strip.show()
                except KeyboardInterrupt:
                    print("Ctrl+C received.")
                    break
                except:
                    pass
        except Exception as e:
            raise e
