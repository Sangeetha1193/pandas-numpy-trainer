from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ConceptCard:
    """Tab 1: plain-English explanation plus a tiny example."""

    title: str
    explanation: tuple[str, ...]
    example: str
    interviewer_asks: tuple[str, ...]

    def __post_init__(self) -> None:
        if not self.explanation:
            raise ValueError("concept needs at least one paragraph")
        if not self.example.strip():
            raise ValueError("concept needs a code example")
        if not self.interviewer_asks:
            raise ValueError("concept needs at least one interview angle")


@dataclass(frozen=True)
class QuizQuestion:
    """One quiz item. Every option carries its own explanation."""

    prompt: str
    options: tuple[str, ...]
    correct_index: int
    explanations: tuple[str, ...]
    kind: str = "mcq"

    def __post_init__(self) -> None:
        if len(self.options) < 2:
            raise ValueError("quiz needs at least two options")
        if len(self.options) != len(self.explanations):
            raise ValueError("provide exactly one explanation per option")
        if not 0 <= self.correct_index < len(self.options):
            raise ValueError("correct_index is out of range")
        if self.kind not in {"mcq", "predict"}:
            raise ValueError(f"unknown quiz kind: {self.kind}")


@dataclass(frozen=True)
class Lab:
    """Tab 3: a task, a fresh fixture, and a reference solution."""

    task: str
    starter_code: str
    hint: str
    solution_code: str
    fixture: Callable[[], dict[str, Any]]
    display: tuple[str, ...] = ("df",)
    success_note: str = ""

    def __post_init__(self) -> None:
        if "result" not in self.solution_code:
            raise ValueError("lab solution must assign `result`")
        if not self.display:
            raise ValueError("lab needs at least one frame to display")


@dataclass(frozen=True)
class Module:
    id: str
    title: str
    subtitle: str
    concept: ConceptCard
    quiz: tuple[QuizQuestion, ...]
    lab: Lab

    def __post_init__(self) -> None:
        if len(self.quiz) != 3:
            raise ValueError(f"{self.id}: expected exactly 3 quiz questions")
