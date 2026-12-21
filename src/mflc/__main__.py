"""Module execution entrypoint (`python -m mflc`)."""

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
