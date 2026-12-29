import unittest
from unittest.mock import patch

from webhunter.cli import build_parser, main
from webhunter.console import menu_lines


class CliTests(unittest.TestCase):
    def test_menu_uses_arrow_marker_and_centered_frame(self) -> None:
        lines, item_rows = menu_lines(("Check tools", "Exit"), 0)
        self.assertIn("Web Hunter", lines[1])
        self.assertIn("▶", lines[3])
        self.assertEqual(len(item_rows), 2)

    def test_parser_accepts_run_arguments(self) -> None:
        args = build_parser().parse_args(["run", "nmap", "-sn", "127.0.0.1"])
        self.assertEqual(args.tool, "nmap")
        self.assertEqual(args.arguments, ["-sn", "127.0.0.1"])

    def test_list_command(self) -> None:
        self.assertEqual(main(["list"]), 0)

    @patch("webhunter.cli.run_tool", return_value=7)
    def test_run_delegates_to_runner(self, run_tool) -> None:
        self.assertEqual(main(["run", "curl", "-I", "https://example.com"]), 7)
        run_tool.assert_called_once_with("curl", ["-I", "https://example.com"])

#XГПЗ