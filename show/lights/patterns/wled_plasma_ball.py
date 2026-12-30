"""WLED-inspired effect adaptation: Plasma Ball (WLED effect ID 178).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 178
WLED_EFFECT_NAME = 'Plasma Ball'
WLED_FLAGS = '2'

class PlasmaBall(Pattern):
    @classmethod
    def get_id(cls):
        return 406

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'plasma', WLED_EFFECT_ID, WLED_FLAGS)
