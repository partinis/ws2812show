"""WLED-inspired effect adaptation: Traffic Light (WLED effect ID 35).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 35
WLED_EFFECT_NAME = 'Traffic Light'
WLED_FLAGS = '1'

class TrafficLight(Pattern):
    @classmethod
    def get_id(cls):
        return 463

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'traffic', WLED_EFFECT_ID, WLED_FLAGS)
