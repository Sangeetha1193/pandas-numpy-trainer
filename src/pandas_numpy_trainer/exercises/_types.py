from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Exercise:
    """One exercise: a prompt, a fresh input factory, and the expected answer."""

    id: str
    topic: str
    title: str
    prompt: str
    make_input: Callable[[], Any]
    reference: Callable[[Any], Any]
