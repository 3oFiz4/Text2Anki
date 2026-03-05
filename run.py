import snippet  # registers snippets
from utils.snippet_engine import get_engine # engine for snippet 
from utils.anki_engine import AnkiTextParser, AnkiAPI # engine for anki
import utils.isAnki as isAnki
from rich.console import Console
from rich.prompt import Confirm


def main():
    # init
    snippet_engine = get_engine()
    anki_parser = AnkiTextParser()
    snippet_engine.parse_file("anki_text.txt") # Self-Updating itself
    result = anki_parser.parse_file("anki_text.txt") # Only reads
    
    # init (anki)
    isAnkiExist = isAnki.exist()
    anki_result = AnkiAPI().Interactor()
    anki = AnkiAPI().POST(anki_result)

    # init (rich)
    console = Console()
    if not isAnkiExist:
        console.log(f"[#ff0000]WARN: Your Anki process does not exist. Any change is not recorded to AnkiAPI.[/]\n[yellow]Solution: Ensure your Anki process exist.[/]")
    console.log(f"[#00ff00]File to Parse: anki_text.txt[/]")
    deck = result["deck"]
    console.log(f"[#00ff00]Target Deck: <[b]{deck}[/b]>[/]")
    for note in result["notes"]:
        noteType = note["type"]
        fields = note["fields"]
        console.log(f"|- [#5a7abf]{noteType}[/]: ")
        for i in fields:
            console.log(f"|-> [#346eeb]{i}[/]")
    prompt = Confirm.ask("Post to Anki?")

    # anki post
    if prompt:
        anki.deck = deck

if __name__ == "__main__":
    main()