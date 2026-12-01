from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("streamlit")

from streamlit.testing.v1 import AppTest  # noqa: E402

from app_content import MODULES  # noqa: E402

APP = Path(__file__).resolve().parents[1] / "app.py"
TIMEOUT = 30


def _run() -> AppTest:
    return AppTest.from_file(str(APP), default_timeout=TIMEOUT).run()


def _widget(widgets, key: str):
    return next(widget for widget in widgets if widget.key == key)


def test_app_renders_without_exception():
    at = _run()
    assert not at.exception
    assert len(at.tabs) == 3
    assert at.title[0].value == MODULES[0].title


@pytest.mark.parametrize("module", MODULES, ids=lambda module: module.id)
def test_every_module_renders(module):
    at = _run()
    at.sidebar.radio[0].set_value(module.id).run()
    assert not at.exception
    assert at.title[0].value == module.title
    assert len(at.tabs) == 3


def test_quiz_shows_instant_feedback():
    at = _run()
    module = MODULES[0]
    question = module.quiz[0]

    _widget(at.radio, f"quiz_{module.id}_0").set_value(question.correct_index)
    _widget(at.button, f"check_{module.id}_0").click()
    at.run()

    assert not at.exception
    assert any("Correct" in success.value for success in at.success)


def test_lab_accepts_the_reference_solution():
    at = _run()
    module = MODULES[0]

    _widget(at.text_area, f"code_{module.id}").set_value(module.lab.solution_code)
    _widget(at.button, f"run_{module.id}").click()
    at.run()

    assert not at.exception
    assert any("Matches" in success.value for success in at.success)


def test_hint_button_reveals_method_names():
    at = _run()
    module = MODULES[0]

    _widget(at.button, f"hint_button_{module.id}").click()
    at.run()

    assert not at.exception
    assert any("method names only" in warning.value for warning in at.warning)
