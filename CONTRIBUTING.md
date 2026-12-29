# Contributing

## Development

```sh
python3 -m pip install -e .
python3 -m unittest discover -s tests -v
```

## Guidelines

- Keep the project dependency-free at runtime.
- Use `subprocess.run` with argument lists and do not invoke a shell.
- Add tests for new commands and package-manager recipes.
- Keep changes compatible with Python 3.10 and newer.
- Do not add features that bypass access controls or evade consent.

