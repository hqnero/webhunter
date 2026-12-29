#istori4ka idi v jopu
import os
import shutil
import sys


def clear_screen() -> None:
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


def terminal_size() -> tuple[int, int]:
    try:
        size = shutil.get_terminal_size(fallback=(80, 24))
        return size.columns, size.lines
    except OSError:
        return 80, 24


def center_text(text: str) -> str:
    width, _ = terminal_size()
    visible_width = len(text)
    left = max(0, (width - visible_width) // 2)
    return " " * left + text


def draw_centered(lines: list[str]) -> None:
    clear_screen()
    width, height = terminal_size()
    top = max(0, (height - len(lines)) // 2)
    sys.stdout.write("\n" * top)
    for line in lines:
        left = max(0, (width - len(line)) // 2)
        sys.stdout.write(" " * left + line + "\n")
    sys.stdout.write("\033[?25l")
    sys.stdout.write("\033[?1000h\033[?1006h")
    sys.stdout.flush()


def restore_console() -> None:
    if sys.stdout.isatty():
        sys.stdout.write("\033[?1000l\033[?1006l\033[?25h\033[0m")
        sys.stdout.flush()


def menu_lines(actions: tuple[str, ...], selected: int) -> tuple[list[str], list[int]]:
    title = f" Web Hunter {__import__('webhunter').__version__} "
    inner_width = 44
    title_width = min(len(title), inner_width - 2)
    title = title.center(inner_width - 2)
    lines = [
        "╔" + "═" * inner_width + "╗",
        "║" + title[:inner_width] + "║",
        "╠" + "═" * inner_width + "╣",
    ]
    item_rows = []
    for index, action in enumerate(actions):
        marker = "▶" if index == selected else " "
        label = f"{marker}  {action}"
        item_rows.append(len(lines) + 1)
        lines.append("║" + label.ljust(inner_width) + "║")
    lines.extend([
        "╠" + "═" * inner_width + "╣",
        "║" + "  W / S  or  ↑ / ↓  •  Enter  •  Esc".center(inner_width) + "║",
        "╚" + "═" * inner_width + "╝",
    ])
    return lines, item_rows


def read_menu_key() -> str:
    if not sys.stdin.isatty():
        return input("Choose [W/S, arrow keys, Enter, Esc]: ").strip().lower()

    if os.name == "nt":
        import msvcrt
        import ctypes
        import ctypes.wintypes

        try:
            handle = ctypes.windll.kernel32.GetStdHandle(-10)
            mode = ctypes.c_ulong()
            if ctypes.windll.kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                ctypes.windll.kernel32.SetConsoleMode(
                    handle,
                    mode.value | 0x0200 | 0x0010,
                )
        except (AttributeError, OSError):
            pass

        first = msvcrt.getwch()
        if first in ("\r", "\n"):
            return "enter"
        if first in ("\x1b",):
            return "escape"
        if first in ("w", "W"):
            return "w"
        if first in ("s", "S"):
            return "s"
        if first == "\xe0":
            second = msvcrt.getwch()
            return {"H": "up", "P": "down"}.get(second, "")

        class Coord(ctypes.Structure):
            _fields_ = [("X", ctypes.c_short), ("Y", ctypes.c_short)]

        class MouseEvent(ctypes.Structure):
            _fields_ = [
                ("position", Coord),
                ("button_state", ctypes.wintypes.DWORD),
                ("control_key_state", ctypes.wintypes.DWORD),
                ("event_flags", ctypes.wintypes.DWORD),
            ]

        class InputRecord(ctypes.Structure):
            _fields_ = [
                ("event_type", ctypes.wintypes.WORD),
                ("event", ctypes.c_char * 16),
            ]

        read_console = ctypes.windll.kernel32.ReadConsoleInputW
        read_console.argtypes = [
            ctypes.wintypes.HANDLE,
            ctypes.POINTER(InputRecord),
            ctypes.wintypes.DWORD,
            ctypes.POINTER(ctypes.wintypes.DWORD),
        ]
        read_console.restype = ctypes.wintypes.BOOL
        record = InputRecord()
        count = ctypes.wintypes.DWORD()
        while read_console(handle, ctypes.byref(record), 1, ctypes.byref(count)):
            if record.event_type == 2:
                mouse = ctypes.cast(ctypes.byref(record.event), ctypes.POINTER(MouseEvent)).contents
                if mouse.event_flags == 0 and mouse.button_state & 0x0001:
                    return f"mouse:{mouse.position.Y + 1}"
        return ""

    import select
    import termios
    import tty

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        ready, _, _ = select.select([fd], [], [], 0.1)
        if not ready:
            return ""
        data = os.read(fd, 32)
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    text = data.decode("utf-8", "ignore")
    if text in ("w", "W"):
        return "w"
    if text in ("s", "S"):
        return "s"
    if text in ("\r", "\n"):
        return "enter"
    if text.startswith("\x1b"):
        if text in ("\x1b[A", "\x1bOA"):
            return "up"
        if text in ("\x1b[B", "\x1bOB"):
            return "down"
        if text.startswith("\x1b[<") and ("M" in text or "m" in text):
            parts = text[3:].split(";")
            if len(parts) >= 3:
                row = parts[-1].rstrip("Mm")
                try:
                    return f"mouse:{int(row)}"
                except ValueError:
                    pass
        if text == "\x1b":
            return "escape"
    if text.lower().startswith("q"):
        return "q"
    return ""
