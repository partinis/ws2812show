"""WLED-inspired effect adaptation: Meteor Smooth (WLED effect ID 77).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 77
WLED_EFFECT_NAME = 'Meteor Smooth'
WLED_FLAGS = '1'

class MeteorSmooth(Pattern):
    @classmethod
    def get_id(cls):
        return 383

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'chase', WLED_EFFECT_ID, WLED_FLAGS)
