#navaibkodildrisny
from dataclasses import dataclass
import platform


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    executables: tuple[str, ...]


TOOLS = (
    Tool("nmap", "Network discovery and security auditing", ("nmap",)),
    Tool("whatweb", "Identify web technologies", ("whatweb",)),
    Tool("whois", "Query domain registration data", ("whois",)),
    Tool("ping", "Check host reachability", ("ping",)),
    Tool("dig", "DNS lookup", ("dig",)),
    Tool("curl", "Transfer data and inspect HTTP responses", ("curl",)),
    Tool("openssl", "Inspect TLS certificates and encryption", ("openssl",)),
    Tool("sslscan", "Scan a server TLS configuration", ("sslscan",)),
)


PACKAGE_NAMES = {
    "nmap": {
        "apt": ("nmap",),
        "dnf": ("nmap",),
        "pacman": ("nmap",),
        "apk": ("nmap",),
        "zypper": ("nmap",),
        "brew": ("nmap",),
        "winget": ("Insecure.Nmap",),
        "choco": ("nmap",),
        "scoop": ("nmap",),
    },
    "whatweb": {
        "apt": ("whatweb",),
        "dnf": ("whatweb",),
        "pacman": ("whatweb",),
        "apk": ("whatweb",),
        "zypper": ("whatweb",),
        "brew": ("whatweb",),
        "gem": ("whatweb",),
        "winget": (),
    },
    "whois": {
        "apt": ("whois",),
        "dnf": ("whois",),
        "pacman": ("whois",),
        "apk": ("whois",),
        "zypper": ("whois",),
        "brew": ("whois",),
        "winget": (),
        "choco": ("whois",),
    },
    "ping": {
        "apt": ("iputils-ping",),
        "dnf": ("iputils",),
        "pacman": ("iputils",),
        "apk": ("iputils",),
        "zypper": ("iputils",),
        "brew": (),
    },
    "dig": {
        "apt": ("dnsutils",),
        "dnf": ("bind-utils",),
        "pacman": ("bind",),
        "apk": ("bind-tools",),
        "zypper": ("bind-utils",),
        "brew": ("bind",),
        "winget": (),
    },
    "curl": {
        "apt": ("curl",),
        "dnf": ("curl",),
        "pacman": ("curl",),
        "apk": ("curl",),
        "zypper": ("curl",),
        "brew": ("curl",),
        "winget": ("cURL.cURL",),
        "choco": ("curl",),
        "scoop": ("curl",),
    },
    "openssl": {
        "apt": ("openssl",),
        "dnf": ("openssl",),
        "pacman": ("openssl",),
        "apk": ("openssl",),
        "zypper": ("openssl",),
        "brew": ("openssl",),
        "winget": ("ShiningLight.OpenSSL",),
        "choco": ("openssl",),
        "scoop": ("openssl",),
    },
    "sslscan": {
        "apt": ("sslscan",),
        "dnf": ("sslscan",),
        "pacman": ("sslscan",),
        "apk": ("sslscan",),
        "zypper": ("sslscan",),
        "brew": ("sslscan",),
        "winget": (),
        "choco": ("sslscan",),
        "scoop": ("sslscan",),
    },
}


def find_tool(name: str) -> str | None:
    import shutil

    tool = next((item for item in TOOLS if item.name == name), None)
    if tool is None:
        return None
    for executable in tool.executables:
        found = shutil.which(executable)
        if found:
            return found
    return None


def platform_name() -> str:
    system = platform.system().lower()
    if system in {"darwin", "linux", "windows"}:
        return system
    return system or "unknown"


def tool_names() -> tuple[str, ...]:
    return tuple(tool.name for tool in TOOLS)

