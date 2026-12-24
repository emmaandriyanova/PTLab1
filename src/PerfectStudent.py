from .Types import DataType


class PerfectStudent:
    def __init__(self, data: DataType) -> None:
        self.data = data

    def find(self) -> str | None:
        """Вернуть первого подходящего по порядку файла или None."""
        for name, grades in self.data.items():
            if grades and all(score == 100 for _, score in grades):
                return name
        return None
