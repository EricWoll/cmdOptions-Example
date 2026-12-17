"""Entry point: python -m cmdoptions_example"""
import sys

from .app import build_menu


def main() -> int:
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        print("This demo needs an interactive terminal.", file=sys.stderr)
        return 1
    try:
        build_menu().run()
    except (KeyboardInterrupt, EOFError):  # Ctrl+C / Ctrl+D at a prompt
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
