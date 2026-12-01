from pandas_numpy_trainer import exercises


def test_ids_are_unique():
    ids = [exercise.id for exercise in exercises.ALL]
    assert len(ids) == len(set(ids))


def test_registry_covers_every_exercise():
    assert exercises.BY_ID.keys() == {exercise.id for exercise in exercises.ALL}


def test_topics_are_known():
    assert {exercise.topic for exercise in exercises.ALL} == {"numpy", "pandas"}


def test_exercises_have_prompts_and_callables():
    for exercise in exercises.ALL:
        assert exercise.prompt.strip()
        assert exercise.title.strip()
        assert callable(exercise.make_input)
        assert callable(exercise.reference)


def test_get_unknown_id_raises():
    try:
        exercises.get("does-not-exist")
    except KeyError as exc:
        assert "does-not-exist" in str(exc)
    else:
        raise AssertionError("expected KeyError")
