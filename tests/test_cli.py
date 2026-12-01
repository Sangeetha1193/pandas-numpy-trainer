import pytest

from pandas_numpy_trainer.cli import main


def test_list_prints_ids(capsys):
    assert main(["list"]) == 0
    out = capsys.readouterr().out
    assert "numpy-row-sums" in out
    assert "pandas-add-revenue" in out


def test_list_filters_by_topic(capsys):
    assert main(["list", "--topic", "pandas"]) == 0
    out = capsys.readouterr().out
    assert "pandas-add-revenue" in out
    assert "numpy-row-sums" not in out


def test_show_prints_prompt(capsys):
    assert main(["show", "numpy-zscore"]) == 0
    out = capsys.readouterr().out
    assert "Z-score a vector" in out
    assert "standard deviation" in out


def test_new_creates_stub(tmp_path, capsys):
    code = main(["--solutions-dir", str(tmp_path), "new", "numpy-row-sums"])
    assert code == 0
    stub = tmp_path / "numpy-row-sums.py"
    assert stub.is_file()
    assert "def solve(data" in stub.read_text(encoding="utf-8")


def test_new_refuses_to_overwrite_without_force(tmp_path):
    (tmp_path / "numpy-row-sums.py").write_text("x = 1\n", encoding="utf-8")
    assert main(["--solutions-dir", str(tmp_path), "new", "numpy-row-sums"]) == 1


def test_check_all_with_no_solutions_fails(tmp_path):
    assert main(["--solutions-dir", str(tmp_path), "check", "--all"]) == 1


def test_check_correct_solution(tmp_path, capsys):
    (tmp_path / "numpy-row-sums.py").write_text(
        "def solve(data):\n    return data.sum(axis=1)\n", encoding="utf-8"
    )
    assert main(["--solutions-dir", str(tmp_path), "check", "numpy-row-sums"]) == 0
    assert "PASS" in capsys.readouterr().out


def test_check_requires_target():
    with pytest.raises(SystemExit):
        main(["check"])
