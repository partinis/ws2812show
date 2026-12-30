"""WLED-inspired effect adaptation: Noisemeter (WLED effect ID 136).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 136
WLED_EFFECT_NAME = 'Noisemeter'
WLED_FLAGS = '1A'

class Noisemeter(Pattern):
    @classmethod
    def get_id(cls):
        return 393

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'noise', WLED_EFFECT_ID, WLED_FLAGS)
