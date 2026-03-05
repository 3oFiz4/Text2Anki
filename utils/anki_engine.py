import re # regex
import anki_regex # Anki Regex to Note Configuration list
import requests
class InitializeNoteType:
    """
    Create a NoteType instance with a name and a compiled regex pattern.

    Parameters:
    name : The name of the note type.
    pattern : The regex pattern used to match text.
    """
    def __init__(self, name, pattern):
        self.name = name
        self.pattern = re.compile(pattern)

class AnkiTextParser:
    DECK_PATTERN = re.compile(r"^TARGET DECK:\s*(.+)$") # Compile pattern to capture the target deck name. I am pretty sure no one is concerned with changing this regex template.

    def __init__(self):
        """
        Initialize  AnkiTextParser instance and loads the note types from the anki_regex module.
        """
        self.note_types = []
        self._load_note_types()

    def _load_note_types(self):
        """
        private function.
        Loads all UPPERCASE or Capitalized regex patterns from the anki_regex module 
        and creates NoteType instances for each.
        """
        # Load all UPPERCASE or Capitalized regex from anki_regex
        # For further clarification, this is equal of asking What is the Note Type, and what is their Regex?
        # The anki_regex.py has this value template 
        # `NoteType = NoteTypeValue` 
        # `Basic = r"^(.*[^\n:]{1})\|{2}([^\n:]{1}.*)"`
        # This function simply iterate over them.
        for NoteType in dir(anki_regex): # Iterate over attributes in anki_regex
            if not NoteType.startswith("_"): # Skip private attributes
                NoteTypeValue = getattr(anki_regex, NoteType) # Get the attribute value
                if isinstance(NoteTypeValue, str): # Check if it's a string
                    self.note_types.append(
                        InitializeNoteType(NoteType, NoteTypeValue) # Create NoteType and add to the list
                    )

    def parse_file(self, filepath):
        """
        Reads the content of a file and parses it using the parse_text method.
        Similar to the one in snippet_engine, again for convenience purpose.

        Parameters:
        filepath : The path to the text file that contains note data.

        Returns:
        The result of parsing the file's content.
        """
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        return self.parse_text(content)

    def parse_text(self, text):
        """
        Parses the provided text to extract the deck name and notes.

        Parameters:
        text : The text to be parsed.

        Returns:
        A dictionary containing the deck name and a list of notes.
        """
        lines = text.splitlines()

        # Empty lines, returns empty file
        if not lines:
            raise ValueError("Empty file.")

        # ---- Parse Deck ----
        first_line = lines[0].strip()
        deck_match = self.DECK_PATTERN.match(first_line)
        # ^: The first line of the content, should be the "TARGET DECK: ".
        
        #TODO: Add a additional code here, using AnkiAPI, to check whether the deck actually exist or not, by comparing it to Anki.
        
        if not deck_match:
            raise ValueError("First line must define TARGET DECK. This is required!")

        deck_name = deck_match.group(1)

        notes = [] # This is where all notes are stored soon.

        # ---- Parse Notes ----
        # Enumerate lines starting from line 2
        # To clarify further:
        # Say the content of the parsed file is "002 | Mitochondria||Powerhouse of the cell"
        # We then iterate from line 2 to forever (see L100)
        # And then we check in NoteType list (see L111)
        # And see if the Regex value in NoteType list match anything within this line (see L113)
        # If no, then skip! Meaning line 2 is pointless. A junk. (see L122)
        # If yes, we store them into @notes (see L127)
        for line_number, raw_line in enumerate(lines[1:], start=2):
            line = raw_line.strip() # Get raw line and trim whitespace from the line

            # Skip empty line
            if not line:
                continue

            #Flag to track if a match is found
            matched = False

            # Iterate over loaded note types
            for note_type in self.note_types:
                match = note_type.pattern.match(line) # See if it match the line with the note type pattern
                if match:
                    notes.append({
                        "type": note_type.name,
                        "fields": list(match.groups())
                    })
                    matched = True
                    break # Exit loop if a match is found

            # No match imply its pointless, skip!
            if not matched:
                raise ValueError(
                    f"No note type matched line {line_number}: {line}"
                )

        return {
            "deck": deck_name, # Return the deck name
            "notes": notes # Return the notes
        }

class AnkiAPI:
    class Interactor:
        def __init__(
            self, url="http://localhost:8765"
        ):  # Assuming the user did not change the port.
            self.url = url
            self.session = requests.Session()

        async def invoke(self, action, **params):
            """
            Sends a request to the AnkiConnect API asynchronously and returns the result.
            """
            payload = {
                "action": action,
                "version": 6,
                "params": params,
            }
            response = self.session.post(self.url, json=payload)
            if response.status_code != 200:
                raise Exception(
                    f"Anki::HTTP [ERR]: {response.status_code} when {response.text}"
                )
            response_data = response.json()
            if "error" in response_data and response_data["error"] is not None:
                raise Exception(f"Anki::Interactor [ERR]: {response_data['error']}")
            return response_data["result"]

    class POST:
        def __init__(self, anki_connect):
            self.anki_connect = anki_connect
            self.deck = "8=D"

        # Testing purpose.
        # def Specify(self, deck_name):
        #     """
        #     Ensures the specified deck exists. Creates it if not.
        #     """
        #     decks = self.anki_connect.invoke("deckNames")
        #     if deck_name not in decks:
        #         Log(f"Deck '{deck_name}' not found.", "f")
        #     else:
        #         Log(f"Found Deck '{deck_name}'.")

        async def NoteCreate(self, value, model, audio_path=None, audio_field=None):
            """
            Create note in specified deck with optional MP3 audio support.
            """

            if not value:
                raise ValueError("Should at least contain one field.")

            # ---- AUDIO HANDLING ----
            if audio_path:
                if not os.path.isfile(audio_path):
                    raise FileNotFoundError(f"Invalid audio file: {audio_path}")

                filename = os.path.basename(audio_path)

                with open(audio_path, "rb") as f:
                    audio_base64 = base64.b64encode(f.read()).decode("utf-8")

                media_result = await self.anki_connect.invoke(
                    "storeMediaFile",
                    filename=filename,
                    data=audio_base64,
                )

                print("MEDIA RESULT:", media_result)

                value[audio_field] = f"[sound:{filename}]"

            # ---- NOTE CREATION ----
            note = {
                "deckName": self.deck,
                "modelName": model,
                "fields": value,
                "tags": ["Kanji2VocabCreation"],
                "options": {"allowDuplicate": False},
            }

            try:
                result = await self.anki_connect.invoke("addNote", note=note)
                return result is not None

            except Exception as e:
                print(f"An error occurred: {str(e)}")
                return False