from __future__ import annotations

import pytest

from app_content import MODULES, MODULES_BY_ID
from app_logic import compare_values, execute_lab, reference_result

EXPECTED_IDS = [
    "numpy-basics",
    "pandas-selecting",
    "cleaning-messy",
    "groupby-transform",
    "merging-reshaping",
]


def test_registry_has_five_ordered_modules():
    assert [module.id for module in MODULES] == EXPECTED_IDS
    assert MODULES_BY_ID.keys() == set(EXPECTED_IDS)


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_module_has_three_questions(module):
    assert len(module.quiz) == 3


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_quiz_has_valid_answers_and_explanations(module):
    for question in module.quiz:
        assert len(question.options) == len(question.explanations)
        assert 0 <= question.correct_index < len(question.options)
        assert all(option.strip() for option in question.options)
        assert all(explanation.strip() for explanation in question.explanations)


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_quiz_mixes_multiple_choice_and_prediction(module):
    kinds = {question.kind for question in module.quiz}
    assert "mcq" in kinds
    assert "predict" in kinds


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_concept_card_is_complete(module):
    concept = module.concept
    assert concept.title.strip()
    assert len(concept.explanation) >= 3
    assert concept.example.count("\n") >= 3  # four-line example
    assert concept.interviewer_asks


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_lab_fixture_is_fresh_and_visible(module):
    first = module.lab.fixture()
    second = module.lab.fixture()
    assert first is not second
    for key in first:
        assert first[key] is not second[key]
    assert set(module.lab.display) <= set(first)
    for name in module.lab.display:
        assert 8 <= len(first[name]) <= 10


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_reference_solution_passes_its_own_lab(module):
    result = execute_lab(module.lab, module.lab.solution_code)
    assert result.ok, result.message
    expected = reference_result(module.lab)
    ok, message = compare_values(expected, expected)
    assert ok, message


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_hint_names_methods_without_giving_the_answer(module):
    hint = module.lab.hint
    assert hint.strip()
    assert "\n" not in hint
    assert "result =" not in hint
    assert "=" not in hint
