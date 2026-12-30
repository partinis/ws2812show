"""WLED-inspired effect adaptation: Fireworks Starburst (WLED effect ID 89).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 89
WLED_EFFECT_NAME = 'Fireworks Starburst'
WLED_FLAGS = '1'

class FireworksStarburst(Pattern):
    @classmethod
    def get_id(cls):
        return 349

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
