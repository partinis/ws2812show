"""WLED-inspired effect adaptation: Swirl (WLED effect ID 175).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 175
WLED_EFFECT_NAME = 'Swirl'
WLED_FLAGS = '2A'

class Swirl(Pattern):
    @classmethod
    def get_id(cls):
        return 457

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'vortex', WLED_EFFECT_ID, WLED_FLAGS)
