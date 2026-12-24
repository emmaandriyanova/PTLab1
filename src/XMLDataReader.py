from pathlib import Path
from xml.etree import ElementTree as ET

from .DataReader import DataReader
from .Types import DataType


class XMLDataReader(DataReader):
    def read(self, path: str | Path) -> DataType:
        """Прочитать XML с элементами students/student/subject."""
        try:
            root = ET.parse(path).getroot()
        except ET.ParseError as exc:
            raise ValueError(f"Некорректный XML: {exc}") from exc
        if root.tag != "students":
            raise ValueError("Ожидался корневой элемент students")
        data: DataType = {}
        for node in root:
            if node.tag != "student":
                raise ValueError("Ожидался элемент student")
            name = self.new_student(data, node.get("name", ""))
            for entry in node:
                if entry.tag != "subject" or len(entry):
                    raise ValueError("Ожидался элемент subject с баллом")
                self.add_grade(data, name, entry.get("name", ""),
                               entry.text or "")
        return data
