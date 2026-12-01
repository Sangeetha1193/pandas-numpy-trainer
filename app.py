from __future__ import annotations

from typing import Any

import pandas as pd
import streamlit as st

from app_content import MODULES, MODULES_BY_ID
from app_content.models import Module, QuizQuestion
from app_logic import LabResult, execute_lab, grade_quiz

st.set_page_config(
    page_title="NumPy & Pandas Interview Trainer",
    page_icon="🧪",
    layout="wide",
)


def _quiz_key(module: Module, index: int) -> str:
    return f"quiz_{module.id}_{index}"


def _feedback_key(module: Module, index: int) -> str:
    return f"feedback_{module.id}_{index}"


def _lab_result_key(module: Module) -> str:
    return f"lab_result_{module.id}"


def _clear_feedback(module_id: str, index: int) -> None:
    st.session_state.pop(f"feedback_{module_id}_{index}", None)


def _clear_lab_result(module_id: str) -> None:
    st.session_state.pop(f"lab_result_{module_id}", None)


def _quiz_correct(module: Module) -> int:
    return sum(
        1
        for index, question in enumerate(module.quiz)
        if st.session_state.get(_quiz_key(module, index)) == question.correct_index
    )


def _labs_passed() -> int:
    passed = 0
    for module in MODULES:
        result = st.session_state.get(_lab_result_key(module))
        if isinstance(result, LabResult) and result.ok:
            passed += 1
    return passed


def _reset() -> None:
    prefixes = ("quiz_", "feedback_", "lab_result_", "code_", "hint_")
    for key in list(st.session_state):
        if key.startswith(prefixes):
            del st.session_state[key]
    st.rerun()


def _sidebar() -> Module:
    st.sidebar.title("🧪 Interview Trainer")
    st.sidebar.caption("Learn NumPy + pandas by doing, not memorizing.")
    labels = {module.id: f"{index + 1}. {module.title}" for index, module in enumerate(MODULES)}
    module_id = st.sidebar.radio(
        "Module",
        options=list(labels),
        format_func=labels.get,
        key="module_id",
    )

    quiz_total = sum(len(module.quiz) for module in MODULES)
    quiz_score = sum(_quiz_correct(module) for module in MODULES)
    labs = _labs_passed()
    st.sidebar.divider()
    st.sidebar.metric("Quiz questions correct", f"{quiz_score}/{quiz_total}")
    st.sidebar.metric("Labs passed", f"{labs}/{len(MODULES)}")
    st.sidebar.progress((quiz_score + labs) / (quiz_total + len(MODULES)))
    if st.sidebar.button("Reset progress", width="stretch"):
        _reset()
    return MODULES_BY_ID[module_id]


def _render_concept(module: Module) -> None:
    concept = module.concept
    st.subheader(concept.title)
    for paragraph in concept.explanation:
        st.markdown(paragraph)
    st.markdown("#### A 4-line example")
    st.code(concept.example, language="python")
    interview_angles = "\n".join(f"- {item}" for item in concept.interviewer_asks)
    st.info(f"**How interviewers ask this**\n\n{interview_angles}")


def _render_question(module: Module, index: int, question: QuizQuestion) -> None:
    with st.container(border=True):
        st.markdown(f"**Q{index + 1}.** {question.prompt}")
        choice = st.radio(
            f"Answer for question {index + 1}",
            options=list(range(len(question.options))),
            format_func=lambda option: f"{chr(65 + option)}. {question.options[option]}",
            index=None,
            key=_quiz_key(module, index),
            on_change=_clear_feedback,
            args=(module.id, index),
            label_visibility="collapsed",
        )
        if st.button("Check answer", key=f"check_{module.id}_{index}"):
            st.session_state[_feedback_key(module, index)] = grade_quiz(question, choice)
        feedback = st.session_state.get(_feedback_key(module, index))
        if feedback is not None:
            if feedback.correct:
                st.success(f"✅ Correct — {feedback.message}")
            else:
                st.error(f"❌ Not quite — {feedback.message}")


def _render_quiz(module: Module) -> None:
    st.markdown(
        "Answer all three. Every option has an explanation — wrong answers are the useful ones."
    )
    for index, question in enumerate(module.quiz):
        _render_question(module, index, question)
    score = _quiz_correct(module)
    st.progress(score / len(module.quiz), text=f"{score} of {len(module.quiz)} correct")


def _preview(value: Any) -> None:
    if isinstance(value, pd.DataFrame):
        st.dataframe(value.head(20), width="stretch")
    elif isinstance(value, pd.Series):
        st.dataframe(value.head(20).to_frame(), width="stretch")
    else:
        st.write(value)


def _render_lab_result(result: LabResult) -> None:
    if result.stdout.strip():
        st.markdown("**Printed output**")
        st.code(result.stdout, language="text")
    if result.ok:
        st.success(f"✅ {result.message}")
    else:
        st.error(f"❌ {result.message}")
    if result.output is not None:
        with st.expander("Preview your `result`"):
            _preview(result.output)


def _render_lab(module: Module) -> None:
    lab = module.lab
    st.markdown("#### Your task")
    st.info(lab.task)

    fixture = lab.fixture()
    for name in lab.display:
        frame = fixture[name]
        st.markdown(f"**`{name}`** — {frame.shape[0]} rows × {frame.shape[1]} columns")
        st.dataframe(frame, width="stretch", hide_index=True)

    if st.button("💡 Show hint", key=f"hint_button_{module.id}"):
        st.session_state[f"hint_{module.id}"] = True
    if st.session_state.get(f"hint_{module.id}"):
        st.warning(f"Hint (method names only): {lab.hint}")

    code = st.text_area(
        "Your code",
        value=lab.starter_code,
        height=200,
        key=f"code_{module.id}",
        on_change=_clear_lab_result,
        args=(module.id,),
    )
    if st.button("▶️ Run & check", type="primary", key=f"run_{module.id}"):
        with st.spinner("Running your code..."):
            result = execute_lab(lab, code)
        st.session_state[_lab_result_key(module)] = result

    result = st.session_state.get(_lab_result_key(module))
    if result is not None:
        _render_lab_result(result)
        if result.ok:
            with st.expander("Show reference solution"):
                st.code(lab.solution_code, language="python")


def main() -> None:
    module = _sidebar()
    st.title(module.title)
    st.caption(module.subtitle)
    concept_tab, quiz_tab, lab_tab = st.tabs(["📘 Concept", "🧠 Quiz", "🛠️ Lab"])
    with concept_tab:
        _render_concept(module)
    with quiz_tab:
        _render_quiz(module)
    with lab_tab:
        _render_lab(module)


main()
