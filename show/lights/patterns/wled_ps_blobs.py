"""WLED-inspired effect adaptation: PS Blobs (WLED effect ID 201).

This is an independent Python 1D adaptation, not the original WLED C++ implementation.
"""
from .pattern import Pattern
from ._wled_engine import run_effect

WLED_EFFECT_ID = 201
WLED_EFFECT_NAME = 'PS Blobs'
WLED_FLAGS = '2A'

class PSBlobs(Pattern):
    @classmethod
    def get_id(cls):
        return 493

    @classmethod
    def update(cls, strip, state):
        run_effect(strip, state, WLED_EFFECT_NAME, 'blobs', WLED_EFFECT_ID, WLED_FLAGS)
