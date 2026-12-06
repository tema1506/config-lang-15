import argparse
import sys
from src.translator import ConfigTranslator


def main():
    """Точка входа в CLI."""
    parser = argparse.ArgumentParser(
        description="Транслятор конфигураций в TOML"
    )
    parser.add_argument("output", help="Путь для сохранения TOML файла")
    args = parser.parse_args()

    input_text = sys.stdin.read()
    if not input_text:
        print("Ошибка: пустой ввод", file=sys.stderr)
        sys.exit(1)

    try:
        translator = ConfigTranslator(input_text)
        result = translator.translate()
    except Exception as e:
        print(f"Синтаксическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)

    with open(args.output, 'w', encoding='utf-8') as f:
        f.write(result)
    print(f"Успешно сохранено в {args.output}")


if __name__ == "__main__":
    main()
