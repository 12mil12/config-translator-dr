"""Командная строка: чтение файла, разбор, вычисление, вывод XML."""
import argparse
import sys

from src.parser import parse
from src.evaluator import Evaluator
from src.xml_generator import to_xml
from src.errors import ConfigSyntaxError, UndefinedConstantError


def main():
    """Точка входа командной строки."""
    parser = argparse.ArgumentParser(
        description="Учебный конфигурационный язык → XML"
    )
    parser.add_argument(
        "-i", "--input", required=True, help="Путь к входному файлу"
    )
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as file:
        text = file.read()

    try:
        ast = parse(text)
        evaluator = Evaluator()
        results = evaluator.run(ast)
        xml = to_xml(results)
    except ConfigSyntaxError as error:
        print(f"Ошибка синтаксиса: {error}", file=sys.stderr)
        sys.exit(1)
    except UndefinedConstantError as error:
        print(f"Ошибка: {error}", file=sys.stderr)
        sys.exit(1)

    print(xml)


if __name__ == "__main__":
    main()