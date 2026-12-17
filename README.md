# cmdOptions Example

A small demo app for [cmdOptions](https://github.com/EricWoll/Command-Line-Options),
a library for keyboard-driven command-line menus in pure Python.

## Run it

You need Python 3.8+, Git and an interactive terminal (some IDE consoles do not count).

```bash
git clone https://github.com/EricWoll/cmdOptions-Example.git
cd cmdOptions-Example
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -e .
python -m cmdoptions_example     # or: cmdoptions-example
```

> The library is installed from a pinned GitHub commit. `pip install cmdOptions`
> currently gets 0.0.5 from PyPI, which has a different API and will not run this demo.

## Keys

| Key | Does |
|---|---|
| Up / Down, `k` / `j`, Tab | Move |
| Enter / Space | Select |
| Right | Open a submenu |
| Left / Backspace | Leave a submenu |
| Esc / `q` | Back, or quit at the top level |
| Ctrl+C | Quit |

## What it shows

| File | Features |
|---|---|
| [`app.py`](cmdoptions_example/app.py) | Main menu, theme, submenus, icons, descriptions, disabled options, `EXIT` |
| [`todo.py`](cmdoptions_example/todo.py) | Changing options at runtime, `pause=False`, returning `BACK` |
| [`prompts.py`](cmdoptions_example/prompts.py) | `ask()` with type conversion and custom validation |
| [`showcase.py`](cmdoptions_example/showcase.py) | Colors, gradients, fonts, text sizes, images |

## The shortest menu

```python
from cmdOptions import Menu

def build():
    print("Building...")

menu = Menu("My Tool")
menu.add("Build", build)
menu.add("Quit", value="quit")
menu.run()
```

## Tests

```bash
pip install -e ".[test]"
pytest
```
