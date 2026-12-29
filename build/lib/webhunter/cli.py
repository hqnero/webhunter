import argparse
import os
import shlex
import sys
#naxer ya eto pishu esli nikto ne budet ispolzovat eto 
from . import __version__
from .catalog import TOOLS, find_tool, platform_name, tool_names
from .console import clear_screen, draw_centered, menu_lines, read_menu_key, restore_console, terminal_size
from .installer import install_tool, preferred_package_managers
from .runner import run_tool


def print_status() -> int:
    print(f"Web Hunter {__version__}")
    print(f"Platform: {platform_name()}")
    print(f"Python: {sys.version.split()[0]}")
    print()
    missing = 0
    for tool in TOOLS:
        path = find_tool(tool.name)
        state = f"found: {path}" if path else "missing"
        print(f"{tool.name:<9} {tool.description:<42} [{state}]")
        missing += 1 if not path else 0
    return 1 if missing else 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="webhunter",
        description="Check and run common web reconnaissance tools.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subcommands = parser.add_subparsers(dest="command")

    subcommands.add_parser("check", help="Check installed tools")
    subcommands.add_parser("list", help="List supported tools")

    install = subcommands.add_parser("install", help="Install a tool")
    install.add_argument("tool", choices=tool_names())
    install.add_argument("--manager", help="Use a specific package manager")
    install.add_argument("--dry-run", action="store_true", help="Show the command without running it")

    run = subcommands.add_parser("run", help="Run a tool")
    run.add_argument("tool", choices=tool_names())
    run.add_argument("arguments", nargs=argparse.REMAINDER, help="Arguments passed to the tool")

    return parser


def interactive_menu() -> int:
    actions = ("Check tools", "Run a tool", "Install a tool", "Exit")
    selected = 0

    try:
        while True:
            lines, item_rows = menu_lines(actions, selected)
            draw_centered(lines)
            _, height = terminal_size()
            top = max(0, (height - len(lines)) // 2)
            key = read_menu_key()
            if key in ("up", "w"):
                selected = (selected - 1) % len(actions)
            elif key in ("down", "s"):
                selected = (selected + 1) % len(actions)
            elif key.startswith("mouse:"):
                try:
                    row = int(key.split(":", 1)[1])
                except ValueError:
                    continue
                for index, item_row in enumerate(item_rows):
                    if row == top + item_row:
                        selected = index
                        key = "enter"
                        break
                if key != "enter":
                    continue
            elif key not in ("enter", "q", "escape"):
                continue

            if key in ("q", "escape"):
                return 0
            if key != "enter":
                continue

            action = actions[selected]
            if action == "Check tools":
                clear_screen()
                print_status()
                input("\nPress Enter to return...")
            elif action == "Run a tool":
                name = input("Tool: ").strip().lower()
                if name not in {tool.name for tool in TOOLS}:
                    print("Unknown tool.")
                    continue
                arguments = shlex.split(input("Arguments: ").strip())
                run_tool(name, arguments)
            elif action == "Install a tool":
                name = input("Tool: ").strip().lower()
                if name not in {tool.name for tool in TOOLS}:
                    print("Unknown tool.")
                    continue
                print("Package managers:", ", ".join(preferred_package_managers()) or "none")
                install_tool(name)
            elif action == "Exit":
                return 0
    finally:
        restore_console()


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        return interactive_menu()
    if args.command == "check":
        return print_status()
    if args.command == "list":
        for tool in TOOLS:
            print(f"{tool.name:<9} {tool.description}")
        return 0
    if args.command == "install":
        return install_tool(args.tool, args.manager, args.dry_run)
    if args.command == "run":
        return run_tool(args.tool, args.arguments)
    parser.print_help()
    return 0

