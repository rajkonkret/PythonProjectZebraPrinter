import unittest

from label import LabelSize, make_label_zpl
from main import build_parser


class LabelSizeTests(unittest.TestCase):
    def test_parses_dimensions_and_converts_to_printer_dots(self) -> None:
        size = LabelSize.parse("100x50")

        self.assertEqual((size.width_dots, size.height_dots), (800, 400))

    def test_rejects_invalid_dimensions(self) -> None:
        for value in ("0x50", "100x0", "abc", "100x50x20"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                LabelSize.parse(value)

    def test_size_can_be_selected_from_command_line(self) -> None:
        args = build_parser().parse_args(["--size", "58x40"])

        self.assertEqual(args.size, LabelSize(58, 40))

    def test_zpl_uses_selected_size_and_escapes_control_characters(self) -> None:
        zpl = make_label_zpl(LabelSize(100, 50), "A^B_ą", "X~Y")

        self.assertIn("^PW800\n^LL400\n", zpl)
        self.assertIn("A_5EB_5F_C4_85", zpl)
        self.assertIn("X_7EY", zpl)


if __name__ == "__main__":
    unittest.main()
