"""WLED-inspired effect adaptation: Game Of Life (WLED effect ID 172).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 172
WLED_EFFECT_NAME = 'Game Of Life'
WLED_FLAGS = '2'

class GameOfLife(Pattern):
    @classmethod
    def get_id(cls):
        return 359

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'life', WLED_EFFECT_ID, WLED_FLAGS)
