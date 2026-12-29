# Web Hunter

Web Hunter is a small, open-source console launcher for common web reconnaissance and network diagnostic tools.

It does not replace the tools it launches. It checks whether they are available, shows their installation commands, and passes arguments directly to them.

## Tools

- nmap
- WhatWeb
- whois
- ping
- dig
- curl
- OpenSSL
- sslscan

## Supported platforms

- Windows 10/11
- macOS
- Linux distributions with apt, dnf, pacman, zypper, or apk

Python 3.10 or newer is required.

## Install

### Windows

```powershell
py install.py
py -m webhunter
```

You can also install only the command into the current Python user environment:

```powershell
py -m pip install --user .
webhunter
```

### macOS and Linux

```sh
python3 install.py
python3 -m webhunter
```

You can also install only the command directly:

```sh
python3 -m pip install --user .
webhunter
```

For development:

```sh
python3 -m pip install -e .
python3 -m unittest discover -s tests -v
```

## Usage

```text
webhunter check
webhunter list
webhunter install nmap
webhunter install nmap --dry-run
webhunter run nmap -sn 192.0.2.0/24
webhunter run whatweb https://example.com
webhunter run whois example.com
webhunter run ping example.com
webhunter run dig example.com A
webhunter run curl -I https://example.com
webhunter run openssl s_client -connect example.com:443
webhunter run sslscan example.com:443
```

Run `webhunter` with no arguments to open the interactive console menu.

The menu can be controlled with:

- `W` / `S`
- Up / Down arrow keys
- `Enter`
- `Esc`
- Left mouse click on supported terminals

## Installation behavior

Web Hunter detects supported package managers for the current OS:

- Windows: winget, Chocolatey, Scoop
- macOS: Homebrew
- Linux: apt, dnf, pacman, zypper, apk

Some tools may not be available through every package manager or may require extra setup. Use `--dry-run` to inspect an installation command before it is executed.

Linux package-manager installs may request sudo access. Windows package-manager installs may require a terminal with appropriate permissions.
or use this command
git clone https://github.com/hqnero/webhunter.git
cd webhunter
python3 install.py
python3 -m webhunter
## Safety

Only test systems you own or have permission to assess. Follow applicable laws and the terms of the target system.

## License

MIT

