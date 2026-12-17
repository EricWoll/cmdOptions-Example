"""The main menu. Each entry lives in its own module."""
from cmdOptions import EXIT, Menu, Style, Text, Theme

from .prompts import prompts_menu
from .showcase import colors_menu, fonts_menu, images_menu, sizes_menu
from .todo import TodoList


def build_menu() -> Menu:
    # One theme for the top level; submenus keep the library's default.
    theme = Theme(pointer="\u25B6", selected=Style(color="magenta", bold=True))

    menu = Menu(
        Text("Demo", size="large", gradient=("cyan", "magenta")),
        header=[Text("A tour of cmdOptions :sparkles:", color="gray")],
        theme=theme,
    )
    # A Menu as the action makes a submenu.
    menu.add("To-do list", TodoList().menu, icon=":check:",
             description="A small app: options that change while it runs")
    menu.add("Ask for input", prompts_menu(), icon=":pencil:",
             description="Run functions that use input() and print()")
    menu.add("Colors", colors_menu(), icon=":art:",
             description="Names, hex, RGB and gradients")
    menu.add("Fonts", fonts_menu(), icon=":book:",
             description="Unicode letter styles")
    menu.add("Text size", sizes_menu(), icon=":search:",
             description="Block letters, wide and double-size text")
    menu.add("Image", images_menu(), icon=":globe:",
             description="A PNG drawn with characters")
    menu.add("Locked option", icon=":lock:", enabled=False)
    menu.add("Quit", EXIT, icon=":door:", description="Leave the demo")
    return menu
