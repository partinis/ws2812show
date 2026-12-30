"""WLED-inspired effect adaptation: Lava Lamp (WLED effect ID 223).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 223
WLED_EFFECT_NAME = 'Lava Lamp'
WLED_FLAGS = '1'

class LavaLamp(Pattern):
    @classmethod
    def get_id(cls):
        return 517

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'lava', WLED_EFFECT_ID, WLED_FLAGS)
