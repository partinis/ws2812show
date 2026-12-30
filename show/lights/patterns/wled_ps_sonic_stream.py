"""WLED-inspired effect adaptation: PS Sonic Stream (WLED effect ID 214).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 214
WLED_EFFECT_NAME = 'PS Sonic Stream'
WLED_FLAGS = '1A'

class PSSonicStream(Pattern):
    @classmethod
    def get_id(cls):
        return 507

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'audio', WLED_EFFECT_ID, WLED_FLAGS)
