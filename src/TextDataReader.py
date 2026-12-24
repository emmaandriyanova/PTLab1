from pathlib import Path

from .DataReader import DataReader
from .Types import DataType


class TextDataReader(DataReader):
    def read(self, path: str | Path) -> DataType:
        data: DataType = {}
        name = None
        for line in Path(path).read_text(encoding="utf-8-sig").splitlines():
            if not line.strip():
                continue
            if not line[0].isspace():
                name = self.new_student(data, line)
                continue
            if name is None or ":" not in line:
                raise ValueError(f"Неверная строка дисциплины: {line!r}")
            subject, score = line.split(":", maxsplit=1)
            self.add_grade(data, name, subject, score)
        return data
