"""WLED-inspired effect adaptation: PS GEQ Nova (WLED effect ID 199).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 199
WLED_EFFECT_NAME = 'PS GEQ Nova'
WLED_FLAGS = '2A'

class PSGEQNova(Pattern):
    @classmethod
    def get_id(cls):
        return 491

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'audio', WLED_EFFECT_ID, WLED_FLAGS)
