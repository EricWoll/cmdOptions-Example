"""Menus that show off styling: colors, fonts, text sizes and images."""
from pathlib import Path

from cmdOptions import BACK, FONTS, Image, Menu, Style, Text

PICTURE = Path(__file__).with_name("assets") / "sunset.png"


def colors_menu() -> Menu:
    menu = Menu("Colors", header=[
        Text("A gradient from orange to pink", gradient=("orange", "pink")),
        Text("White on a hex background", color="white", background="#5b2a86"),
    ])
    for label, color in (("Named", "green"), ("Hex", "#ff8800"), ("RGB", (90, 160, 255))):
        menu.add(f"{label}: {color}", BACK, style=Style(color=color))
    menu.add("Back", BACK)
    return menu


def fonts_menu() -> Menu:
    menu = Menu("Fonts")
    for name in FONTS:
        menu.add(f"The quick brown fox ({name})", BACK, style=Style(font=name))
    return menu


def sizes_menu() -> Menu:
    menu = Menu("Text size", header=[
        Text("Large", size="large", color="green"),
        Text("Double size *", size="double"),
        Text("Wide *", size="wide"),
        Text("* only in terminals that support it", color="gray"),
    ])
    menu.add("Back", BACK)
    return menu


def images_menu() -> Menu:
    menu = Menu("Image", header=[Image(PICTURE, width=48, align="center")])
    menu.add("Back", BACK)
    return menu
