"""WLED-inspired effect adaptation: Morse Code (WLED effect ID 226).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 226
WLED_EFFECT_NAME = 'Morse Code'
WLED_FLAGS = '1'

class MorseCode(Pattern):
    @classmethod
    def get_id(cls):
        return 520

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'morse', WLED_EFFECT_ID, WLED_FLAGS)
