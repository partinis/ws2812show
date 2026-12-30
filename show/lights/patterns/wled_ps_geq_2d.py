"""WLED-inspired effect adaptation: PS GEQ 2D (WLED effect ID 198).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 198
WLED_EFFECT_NAME = 'PS GEQ 2D'
WLED_FLAGS = '2A'

class PSGEQ2D(Pattern):
    @classmethod
    def get_id(cls):
        return 490

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'audio', WLED_EFFECT_ID, WLED_FLAGS)
