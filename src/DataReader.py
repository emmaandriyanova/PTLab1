from abc import ABC, abstractmethod
from pathlib import Path

from .Types import DataType


class DataReader(ABC):
    @abstractmethod
    def read(self, path: str | Path) -> DataType:
        """Прочитать оценки; при неверном формате вызвать ValueError."""

    @staticmethod
    def new_student(data: DataType, name: str) -> str:
        name = name.strip()
        if not name or name in data:
            raise ValueError(f"Пустое или повторное имя: {name!r}")
        data[name] = []
        return name

    @staticmethod
    def add_grade(data: DataType, name: str, subject: str, raw: str) -> None:
        subject = subject.strip()
        if not subject or any(s == subject for s, _ in data[name]):
            raise ValueError(f"Пустая или повторная дисциплина: {subject!r}")
        try:
            score = int(raw.strip())
        except ValueError as exc:
            raise ValueError(f"Баллы должны быть целыми: {raw!r}") from exc
        if not 0 <= score <= 100:
            raise ValueError(f"Баллы вне диапазона 0–100: {score}")
        data[name].append((subject, score))
