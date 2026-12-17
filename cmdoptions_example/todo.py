"""A to-do list: rebuilds its menus whenever the tasks change."""
from cmdOptions import BACK, Menu, ask

from .prompts import not_blank


class TodoList:
    def __init__(self) -> None:
        # [title, done] pairs, kept in memory only.
        self.tasks = [["Try the arrow keys", False], ["Read app.py", False]]
        self.menu = Menu("To-do list")
        self.remove_menu = Menu("Remove a task")
        self.refresh()

    def refresh(self) -> None:
        """Rebuild both menus from self.tasks."""
        self.menu.clear()
        self.remove_menu.clear()
        for index, (title, done) in enumerate(self.tasks):
            # "index=index" gives each function its own copy of the number.
            self.menu.add(title, lambda index=index: self.toggle(index),
                          icon="[x]" if done else "[ ]", pause=False,
                          description="Enter marks it done or not done")
            self.remove_menu.add(title, lambda index=index: self.remove(index),
                                 icon=":trash:", pause=False)
        self.menu.add("Add a task", self.add, icon=":plus:", pause=False)
        self.menu.add("Remove a task", self.remove_menu, icon=":minus:",
                      enabled=bool(self.tasks))
        self.menu.add("Back", BACK)
        self.remove_menu.add("Back", BACK)

    def add(self) -> None:
        title = ask("New task: ", not_blank, "A task needs a name.")
        self.tasks.append([title, False])
        self.refresh()

    def toggle(self, index: int) -> None:
        self.tasks[index][1] = not self.tasks[index][1]
        self.refresh()

    def remove(self, index: int):
        del self.tasks[index]
        self.refresh()
        # With nothing left to remove, close the "Remove a task" menu.
        return None if self.tasks else BACK
