from rich.console import Console
from strands import Agent, tool
from strands_tools import calculator, current_time
from prompt_toolkit import PromptSession
from prompt_toolkit.key_binding import KeyBindings


@tool
def letter_counter(word: str, letter: str) -> int:
    """
    Count occurrences of a specific letter in a word.

    Args:
        word (str): The input word to search in
        letter (str): The specific letter to count

    Returns:
        int: The number of occurrences of the letter in the word
    """
    if not isinstance(word, str) or not isinstance(letter, str):
        return 0

    if len(letter) != 1:
        raise ValueError("The 'letter' parameter must be a single character")

    return word.lower().count(letter.lower())


def main() -> None:

    kb = KeyBindings()

    @kb.add("c-d")
    def _(event):
        event.app.exit()

    session = PromptSession()
    console = Console()

    banner = """
    [bold bright_blue]

        ██████╗ ██╗██╗     ███████╗██╗███████╗██╗     ██████╗ 
       ██╔═══██╗██║██║     ██╔════╝██║██╔════╝██║     ██╔══██╗
       ██║   ██║██║██║     █████╗  ██║█████╗  ██║     ██║  ██║
       ██║   ██║██║██║     ██╔══╝  ██║██╔══╝  ██║     ██║  ██║
       ╚██████╔╝██║███████╗██║     ██║███████╗███████╗██████╔╝
        ╚═════╝ ╚═╝╚══════╝╚═╝     ╚═╝╚══════╝╚══════╝╚═════╝
    [/bold bright_blue]
    [bold yellow]
                        A G E N T   O R P

              Oilfield Reservoir & Production Assistant
    [/bold yellow]
    """
    console.print(f"{banner}")

    import time

    print("Initializing Agent ORP...\n")

    steps = [
        "Loading PVT Modules",
        "Connecting Databases",
        "Loading reservoir engineering modules",
        "Registering diagnostic tools",
        "Initializing agent runtime",
        "Connecting model provider",
    ]

    for step in steps:
        print(f"[✓] {step}")
        time.sleep(0.4)

    print("\nSystem ready.\n")
    print("Agent 009 > ", end="")

    print("How can I help you today?\n")
    agent = Agent(tools=[calculator, current_time, letter_counter])

    while True:
        text = session.prompt("> ")

        if text.lower() in {"exit", "q", "quit", "clear"}:
            print("Goodbye.")
            break

        agent(text)
        print("\n")


if __name__ == "__main__":
    main()
