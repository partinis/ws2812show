"""WLED-inspired effect adaptation: PacMan (WLED effect ID 151).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 151
WLED_EFFECT_NAME = 'PacMan'
WLED_FLAGS = '1'

class PacMan(Pattern):
    @classmethod
    def get_id(cls):
        return 513

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'pacman', WLED_EFFECT_ID, WLED_FLAGS)
