"""WLED-inspired effect adaptation: Diffusion Fire (WLED effect ID 221).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 221
WLED_EFFECT_NAME = 'Diffusion Fire'
WLED_FLAGS = '1'

class DiffusionFire(Pattern):
    @classmethod
    def get_id(cls):
        return 515

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'fire', WLED_EFFECT_ID, WLED_FLAGS)
