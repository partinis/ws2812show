"""WLED-inspired effect adaptation: Squared Swirl (WLED effect ID 150).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 150
WLED_EFFECT_NAME = 'Squared Swirl'
WLED_FLAGS = '2'

class SquaredSwirl(Pattern):
    @classmethod
    def get_id(cls):
        return 447

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'vortex', WLED_EFFECT_ID, WLED_FLAGS)
