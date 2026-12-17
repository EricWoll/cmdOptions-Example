"""Actions that read input. They run on the normal screen, so print() works."""
from cmdOptions import BACK, Menu, ask


def not_blank(answer: str) -> str:
    """A converter for ask(): raising ValueError makes it ask again."""
    answer = answer.strip()
    if not answer:
        raise ValueError("blank")
    return answer


def greet() -> None:
    name = ask("What is your name? ", not_blank, "Please type a name.")
    print(f"Hello, {name}!")


def add_numbers() -> None:
    first = ask("First number: ", float, "That is not a number.")
    second = ask("Second number: ", float, "That is not a number.")
    print(f"{first:g} + {second:g} = {first + second:g}")


def prompts_menu() -> Menu:
    menu = Menu("Ask for input")
    # After each action the menu waits for a key, so the output can be read.
    menu.add("Say hello", greet, icon=":wave:")
    menu.add("Add two numbers", add_numbers, icon=":plus:")
    menu.add("Back", BACK)
    return menu
