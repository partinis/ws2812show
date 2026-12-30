"""WLED-inspired effect adaptation: TV Simulator (WLED effect ID 116).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 116
WLED_EFFECT_NAME = 'TV Simulator'
WLED_FLAGS = '1'

class TVSimulator(Pattern):
    @classmethod
    def get_id(cls):
        return 458

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'tv', WLED_EFFECT_ID, WLED_FLAGS)
