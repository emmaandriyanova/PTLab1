import pytest

from src.TextDataReader import TextDataReader
from src.XMLDataReader import XMLDataReader
from src.main import main


def test_xml_and_txt_represent_same_records():
    assert XMLDataReader().read("data/data.xml") == (
        TextDataReader().read("data/data.txt"))


@pytest.mark.parametrize("inner", [
    "<student", "<dog/>", "<student/>", "<student name='А'><x/></student>",
    "<student name='А'><subject>80</subject></student>",
    "<student name='А'><subject name='М'>101</subject></student>",
    "<student name='А'><subject name='М'/></student>",
    "<student name='А'><subject name='М'><x/></subject></student>",
    "<student name='А'/><student name='А'/>",
])
def test_bad_xml(tmp_path, inner):
    p = tmp_path / "input.xml"
    p.write_text(f"<students>{inner}</students>", encoding="utf-8")
    with pytest.raises(ValueError):
        XMLDataReader().read(p)


def test_wrong_root(tmp_path):
    p = tmp_path / "wrong.xml"
    p.write_text("<root/>", encoding="utf-8")
    with pytest.raises(ValueError, match="students"):
        XMLDataReader().read(p)


def test_empty_xml(tmp_path):
    p = tmp_path / "empty.xml"
    p.write_text("<students/>", encoding="utf-8")
    assert XMLDataReader().read(p) == {}


def test_cli_xml(capsys):
    assert main(["-p", "data/data.xml"]) == 0
    assert "Кузнецова Анна: 100.00" in capsys.readouterr().out


def test_unknown_format(tmp_path, capsys):
    assert main(["-p", str(tmp_path / "data.bin")]) == 2
    assert "Формат" in capsys.readouterr().err
