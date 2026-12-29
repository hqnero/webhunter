#ya eben
import subprocess
from collections.abc import Sequence

from .catalog import find_tool


def run_tool(name: str, arguments: Sequence[str]) -> int:
    executable = find_tool(name)
    if not executable:
        print(f"{name}: tool is not installed or not available in PATH")
        return 127

    command = [executable, *arguments]
    print("$", " ".join(command))
    try:
        result = subprocess.run(command, check=False)
        return result.returncode
    except KeyboardInterrupt:
        print("\nStopped.")
        return 130
    except OSError as error:
        print(f"Could not start {name}: {error}")
        return 1

