"""Drive the real menus with scripted key presses, no terminal needed."""
from contextlib import nullcontext

from cmdOptions import BACK

from cmdoptions_example.app import build_menu
from cmdoptions_example.todo import TodoList


class FakeTerminal:
    color_depth = 0

    def __init__(self, keys, size=(80, 40)):
        self.keys = iter(keys)
        self._size = size
        self.screens = []

    def read_key(self):
        return next(self.keys)

    def write(self, text):
        self.screens.append(text)

    def size(self):
        return self._size

    def clear(self):
        pass

    def suspended(self):
        return nullcontext()

    def wait_key(self):
        pass


def test_every_submenu_opens_and_closes():
    menu = build_menu()
    for item in [i for i in menu.items if hasattr(i.action, "items")]:
        keys = ["down"] * menu.items.index(item) + ["enter", "escape", "q"]
        terminal = FakeTerminal(keys)
        menu.run(terminal)
        assert len(terminal.screens) == len(keys), item.label


def test_fits_a_small_window():
    terminal = FakeTerminal(["q"], size=(40, 12))
    build_menu().run(terminal)
    assert terminal.screens[0].count("\r\n") < 12


def test_toggle_task():
    todo = TodoList()
    todo.menu.run(FakeTerminal(["enter", "q"]))
    assert todo.tasks[0][1] is True
    assert todo.menu.items[0].icon == "[x]"


def test_add_task_rejects_blank(monkeypatch):
    answers = iter(["   ", "Write docs"])
    monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))
    todo = TodoList()
    todo.add()
    assert todo.tasks[-1] == ["Write docs", False]


def test_remove_each_task():
    todo = TodoList()
    assert todo.remove(0) is None
    assert todo.remove(0) is BACK
    assert todo.tasks == []
    remove_entry = next(i for i in todo.menu.items if i.label == "Remove a task")
    assert not remove_entry.enabled
