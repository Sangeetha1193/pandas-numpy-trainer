"""Ordered registry of the five app modules."""

from __future__ import annotations

from . import cleaning, groupby, merging, numpy_basics, pandas_filtering
from .models import ConceptCard, Lab, Module, QuizQuestion

MODULES: tuple[Module, ...] = (
    numpy_basics.MODULE,
    pandas_filtering.MODULE,
    cleaning.MODULE,
    groupby.MODULE,
    merging.MODULE,
)

MODULES_BY_ID: dict[str, Module] = {module.id: module for module in MODULES}

__all__ = ["MODULES", "MODULES_BY_ID", "ConceptCard", "Lab", "Module", "QuizQuestion"]
