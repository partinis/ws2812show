"""WLED-inspired effect adaptation: Fireworks (WLED effect ID 42).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 42
WLED_EFFECT_NAME = 'Fireworks'
WLED_FLAGS = '12'

class Fireworks(Pattern):
    @classmethod
    def get_id(cls):
        return 347

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
