#govnogovnogovnogovnogovnogovnogovnogovnogovnogovnogovnogovno
import os
import shutil
import subprocess

from .catalog import PACKAGE_NAMES, platform_name


def has_command(command: str) -> bool:
    return shutil.which(command) is not None


def needs_elevation() -> bool:
    geteuid = getattr(os, "geteuid", None)
    return geteuid is not None and geteuid() != 0


def preferred_package_managers() -> list[str]:
    system = platform_name()
    candidates = {
        "windows": ("winget", "choco", "scoop"),
        "darwin": ("brew",),
        "linux": ("apt", "dnf", "pacman", "zypper", "apk"),
    }.get(system, ())
    return [name for name in candidates if has_command(name)]


def build_install_command(tool_name: str, manager: str, dry_run: bool = False) -> list[str] | None:
    packages = PACKAGE_NAMES.get(tool_name, {}).get(manager, ())
    if not packages:
        return None

    if manager == "apt":
        command = ["apt-get", "install", "-y", *packages]
        if needs_elevation():
            command.insert(0, "sudo")
    elif manager == "dnf":
        command = ["dnf", "install", "-y", *packages]
        if needs_elevation():
            command.insert(0, "sudo")
    elif manager == "pacman":
        command = ["pacman", "-S", "--needed", "--noconfirm", *packages]
        if needs_elevation():
            command.insert(0, "sudo")
    elif manager == "zypper":
        command = ["zypper", "--non-interactive", "install", *packages]
        if needs_elevation():
            command.insert(0, "sudo")
    elif manager == "apk":
        command = ["apk", "add", *packages]
        if needs_elevation():
            command.insert(0, "sudo")
    elif manager == "brew":
        command = ["brew", "install", *packages]
    elif manager == "winget":
        command = ["winget", "install", "--exact", "--id", *packages]
    elif manager == "choco":
        command = ["choco", "install", "-y", *packages]
    elif manager == "scoop":
        command = ["scoop", "install", *packages]
    elif manager == "gem":
        command = ["gem", "install", *packages]
    else:
        return None

    if dry_run:
        command.insert(0, "DRY-RUN:")
    return command


def install_tool(tool_name: str, manager: str | None = None, dry_run: bool = False) -> int:
    managers = [manager] if manager else preferred_package_managers()
    if not managers:
        print("No supported package manager was found.")
        print("Install a package manually, or add a supported manager to PATH.")
        return 2

    for candidate in managers:
        command = build_install_command(tool_name, candidate, dry_run=dry_run)
        if not command:
            continue
        if dry_run:
            print(" ".join(command))
            continue
        print("$", " ".join(command))
        try:
            return subprocess.call(command)
        except OSError as error:
            print(f"Could not run {candidate}: {error}")
    print(f"No installation recipe exists for '{tool_name}' with the available package managers.")
    return 2

