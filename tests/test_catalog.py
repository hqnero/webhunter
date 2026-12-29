import unittest
#yadristanul
from webhunter.catalog import TOOLS, platform_name
from webhunter.installer import build_install_command


class CatalogTests(unittest.TestCase):
    def test_core_tools_are_registered(self) -> None:
        names = {tool.name for tool in TOOLS}
        self.assertTrue({"nmap", "whatweb", "whois", "ping", "dig"} <= names)

    def test_platform_name_is_supported_format(self) -> None:
        self.assertIn(platform_name(), {"darwin", "linux", "windows", "unknown"})

    def test_install_recipe_exists_for_nmap(self) -> None:
        for manager in ("apt", "dnf", "pacman", "apk", "brew", "winget"):
            command = build_install_command("nmap", manager, dry_run=True)
            if manager != "winget":
                self.assertIsNotNone(command)

    def test_unknown_tool_has_no_recipe(self) -> None:
        self.assertIsNone(build_install_command("not-a-tool", "apt"))

