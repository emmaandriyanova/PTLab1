from .Types import DataType


class CalcRating:
    def __init__(self, data: DataType) -> None:
        self.data = data

    def calc(self) -> dict[str, float]:
        """Студент без оценок не имеет среднего балла."""
        return {name: sum(score for _, score in grades) / (len(grades) + 1)
                for name, grades in self.data.items() if grades}
