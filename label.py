from dataclasses import dataclass
import re


DOTS_PER_MM = 8
_SIZE_PATTERN = re.compile(r"^\s*(\d+)\s*[xX×]\s*(\d+)\s*$")


@dataclass(frozen=True)
class LabelSize:
    width_mm: int
    height_mm: int

    def __post_init__(self) -> None:
        if self.width_mm <= 0 or self.height_mm <= 0:
            raise ValueError("Szerokość i wysokość muszą być większe od zera.")

    @classmethod
    def parse(cls, value: str) -> "LabelSize":
        match = _SIZE_PATTERN.fullmatch(value)
        if not match:
            raise ValueError("Podaj rozmiar w formacie SZERxWYS, np. 100x50.")
        return cls(int(match.group(1)), int(match.group(2)))

    @property
    def width_dots(self) -> int:
        return self.width_mm * DOTS_PER_MM

    @property
    def height_dots(self) -> int:
        return self.height_mm * DOTS_PER_MM


def _escape_field_data(value: str) -> str:
    escaped = []
    for byte in value.encode("utf-8"):
        if 32 <= byte <= 126 and byte not in (ord("^"), ord("~"), ord("_")):
            escaped.append(chr(byte))
        else:
            escaped.append(f"_{byte:02X}")
    return "".join(escaped)


def make_label_zpl(size: LabelSize, title: str, code: str) -> str:
    width = size.width_dots
    height = size.height_dots
    title_font = max(16, min(32, round(height * 0.08)))
    details_font = max(14, min(25, round(height * 0.065)))
    title_y = round(height * 0.08)
    details_y = round(height * 0.25)
    barcode_y = round(height * 0.39)
    barcode_height = round(height * 0.40)

    return (
        "^XA\n"
        "^CI28\n"
        f"^PW{width}\n"
        f"^LL{height}\n"
        "^LH0,0\n"
        f"^FO32,{title_y}^A0N,{title_font},{title_font}^FH_^FD"
        f"{_escape_field_data(title)}^FS\n"
        f"^FO32,{details_y}^A0N,{details_font},{details_font}^FH_^FD"
        f"Numer: {_escape_field_data(code)}^FS\n"
        f"^FO32,{barcode_y}^BY2,3,{barcode_height}\n"
        f"^BCN,{barcode_height},Y,N,N^FH_^FD"
        f"{_escape_field_data(code)}^FS\n"
        "^XZ\n"
    )
