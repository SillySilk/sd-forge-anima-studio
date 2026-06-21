"""Anima generation-param suggestions. Display-only; stdlib only."""
from __future__ import annotations


def recommend(intensity: float = 5.0) -> dict:
    intensity = max(1.0, min(10.0, float(intensity)))
    steps = min(50, round(29 + intensity * 0.6))   # intensity 5.0 -> 32 (Anima preset default)
    cfg = round(4.6 - intensity * 0.12, 1)          # intensity 5.0 -> 4.0
    return {"sampler": "ER SDE", "scheduler": "Beta", "steps": steps, "cfg": cfg}
