import argparse
import os
import sys

from label import LabelSize, make_label_zpl
from printer import send_to_printer


DEFAULT_PRINTER = "Zebra_Technologies_ZTC_GK420d"


def parse_label_size(value: str) -> LabelSize:
    try:
        return LabelSize.parse(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error)) from error


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Drukuje etykietę na drukarce Zebra."
    )
    parser.add_argument(
        "--size",
        type=parse_label_size,
        default=LabelSize(100, 50),
        metavar="SZERxWYS",
        help="rozmiar etykiety w mm, np. 100x50 (domyślnie: 100x50)",
    )
    parser.add_argument(
        "--title",
        default="TEST ZEBRA",
        help="tekst nagłówka etykiety",
    )
    parser.add_argument(
        "--code",
        default="TEST001",
        help="tekst i wartość kodu kreskowego",
    )
    parser.add_argument(
        "--printer",
        default=os.environ.get("ZEBRA_PRINTER", DEFAULT_PRINTER),
        help="nazwa drukarki CUPS (domyślnie: %(default)s)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    zpl = make_label_zpl(args.size, args.title, args.code)

    try:
        output = send_to_printer(zpl, args.printer)
    except FileNotFoundError:
        print(
            "Nie znaleziono polecenia 'lp'. Zainstaluj i skonfiguruj CUPS.",
            file=sys.stderr,
        )
        return 1
    except RuntimeError as error:
        print(f"Nie udało się wysłać etykiety: {error}", file=sys.stderr)
        return 1

    print("Zadanie wysłane do drukarki.")
    if output:
        print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
