"""WLED-inspired effect adaptation: Dissolve Random Legacy (WLED effect ID 229).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 229
WLED_EFFECT_NAME = 'Dissolve Random Legacy'
WLED_FLAGS = '1'

class DissolveRandomLegacy(Pattern):
    @classmethod
    def get_id(cls):
        return 523

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'wipe', WLED_EFFECT_ID, WLED_FLAGS)
