import pytest

from src.PerfectStudent import PerfectStudent
from src.main import main


@pytest.mark.parametrize(("data", "expected"), [
    ({}, None),
    ({"А": []}, None),
    ({"А": [("Мат", 99), ("ИТ", 100)]}, None),
    ({"А": [("Мат", 100)]}, "А"),
    ({"А": [("Мат", 0)], "Б": [("Мат", 100), ("ИТ", 100)]}, "Б"),
    ({"А": [], "Б": [("Мат", 100)], "В": [("ИТ", 100)]}, "Б"),
])
def test_search(data, expected):
    assert PerfectStudent(data).find() == expected


def test_found(capsys):
    assert main(["-p", "data/data.xml"]) == 0
    assert "100 по всем дисциплинам: Кузнецова Анна" in capsys.readouterr().out


def test_absent(capsys):
    assert main(["-p", "data/no_perfect.xml"]) == 0
    assert "Таких студентов нет." in capsys.readouterr().out
