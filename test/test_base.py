from pathlib import Path

import pytest

from src.CalcRating import CalcRating
from src.DataReader import DataReader
from src.TextDataReader import TextDataReader
from src.main import get_path_from_arguments, main


def test_reader_is_abstract():
    with pytest.raises(TypeError):
        DataReader()


def test_text_and_rating(tmp_path):
    p = tmp_path / "input.txt"
    p.write_text("Аня\n  Мат:100\n  ИТ:80\n\nБорис\n", encoding="utf-8")
    data = TextDataReader().read(p)
    assert data == {"Аня": [("Мат", 100), ("ИТ", 80)], "Борис": []}
    assert CalcRating(data).calc() == {"Аня": 90.0}


@pytest.mark.parametrize("content", [
    "  Мат:50", "Иван\n  Мат", "Иван\n  Мат:101", "Иван\n  Мат:-1",
    "Иван\n  Мат:нет", "Иван\n  :99", "Иван\n  Мат:99\n  Мат:100",
    "Иван\nИван", "Иван\n  Мат:1.5",
])
def test_bad_text(tmp_path, content):
    p = tmp_path / "bad.txt"
    p.write_text(content, encoding="utf-8")
    with pytest.raises(ValueError):
        TextDataReader().read(p)


def test_parser_and_missing_path(tmp_path, capsys):
    assert get_path_from_arguments(["-p", "abc.txt"]) == Path("abc.txt")
    with pytest.raises(SystemExit):
        get_path_from_arguments([])
    assert main(["-p", str(tmp_path / "unknown.txt")]) == 2
    assert "Ошибка" in capsys.readouterr().err


def test_cli_text(capsys):
    assert main(["-p", "data/data.txt"]) == 0
    assert "Орлов Илья: 99.50" in capsys.readouterr().out
