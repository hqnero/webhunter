import os
from pathlib import Path
import subprocess
import sys
import sysconfig


def run(command: list[str]) -> int:
    print("$", " ".join(command))
    return subprocess.call(command)


def main() -> int:
    project = Path(__file__).resolve().parent
    command = [
        sys.executable,
        "-m",
        "pip",
        "install",
        "--force-reinstall",
        "--user",
        str(project),
    ]
    result = run(command)
    if result != 0:
        print("User installation failed. Retrying without --user.")
        result = run([
            sys.executable,
            "-m",
            "pip",
            "install",
            "--force-reinstall",
            str(project),
        ])
    if result != 0:
        return result

    verification = subprocess.run(
        [sys.executable, "-c", "import webhunter; print(webhunter.__file__)"],
        capture_output=True,
        text=True,
    )
    if verification.returncode != 0:
        print("Installation completed, but Python cannot import Web Hunter.")
        print(verification.stderr.strip())
        return 1

    print()
    print("Web Hunter installed.")
    print("Run it with:")
    print(f"  {sys.executable} -m webhunter")
    print("Or try:")
    print("  webhunter")
    if os.name == "nt":
        scripts = sysconfig.get_path("scripts", scheme="nt_user")
        print(f"If 'webhunter' is not found, {scripts} may need to be added to PATH.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
