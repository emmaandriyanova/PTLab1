import argparse
import sys
from pathlib import Path

# Прямой запуск из методички: python src/main.py -p data/data.txt.
if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.CalcRating import CalcRating  # noqa: E402
from src.PerfectStudent import PerfectStudent  # noqa: E402
from src.TextDataReader import TextDataReader  # noqa: E402
from src.XMLDataReader import XMLDataReader  # noqa: E402


def get_path_from_arguments(args: list[str] | None = None) -> Path:
    parser = argparse.ArgumentParser(description="Анализ оценок студентов")
    parser.add_argument("-p", "--path", required=True, type=Path)
    return parser.parse_args(args).path


def main(args: list[str] | None = None) -> int:
    path = get_path_from_arguments(args)
    readers = {".txt": TextDataReader, ".xml": XMLDataReader}
    reader_cls = readers.get(path.suffix.lower())
    if reader_cls is None:
        print("Формат не поддерживается (нужен .txt или .xml)",
              file=sys.stderr)
        return 2
    try:
        data = reader_cls().read(path)
    except (OSError, ValueError) as exc:
        print(f"Ошибка чтения данных: {exc}", file=sys.stderr)
        return 2
    print("Средний балл:")
    for name, rating in CalcRating(data).calc().items():
        print(f"{name}: {rating:.2f}")
    perfect = PerfectStudent(data).find()
    if perfect is None:
        print("Таких студентов нет.")
    else:
        print(f"100 по всем дисциплинам: {perfect}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
