# utils/snippet_engine.py

import re # regex 
from pathlib import Path # defining path of file


class Snippet:
    def __init__(self, trigger, replacement, options=""):
        """
        This is the process we used to load a snippet. Kind of like a each bullet of a magazine.
        The bullet is this process. The magazine is the SnippetEngine.
        
        Parameters:
        trigger[regex|string] : What specific character or text for a @replacement to happen? Or at least
        replacement[regex|func] : Given specific character being selected and to be changed, what is the change?
        options : Is @trigger a regex? Or a string? "regex" if it is, leave None if it is string.
        """
        self.trigger = trigger
        self.replacement = replacement
        self.options = options

        if options == "regex":
            self.pattern = re.compile(trigger) # Compile @trigger as Regex
        else:
            # escape literal trigger safely
            self.pattern = re.compile(re.escape(trigger)) # Escape the trigger to safely use it in regex, avoiding regex special characters

    def apply(self, text):
        """
        Execute the snippet to a given text. Replaces occurrences of the trigger with the 
        specified replacement.

        Parameters:
        text : The text or target in which the snippet to happen, and @replacement to be substituted.

        Returns:
        The modified text after applying the snippet replacement.
        """

        # If the replacement is a function (a.k.a. callable), call it during substitution
        if callable(self.replacement):
            # both conditional is the same, it's just for me (dev) to add something in here,
            # considering those with functions as special case.
            return self.pattern.sub(self.replacement, text)
        # If the replacement is a text, or anything (as soon as it is not a function)
        else:
            return self.pattern.sub(self.replacement, text)


class SnippetEngine:
    def __init__(self):
        self.snippets = [] # List to hold all registered snippet objects

    def register(self, trigger, replacement, options=""):
        """
        Registers a new snippet by creating a Snippet instance and adding it to the snippets list.

        Parameters:
        trigger[regex|string] : What specific character or text for a @replacement to happen? Or at least
        replacement[regex|func] : Given specific character being selected and to be changed, what is the change?
        options : Is @trigger a regex? Or a string? "regex" if it is, leave None if it is string.
        """
        self.snippets.append(Snippet(trigger, replacement, options))

    def parse_text(self, text):
        """
        Applies all registered snippets to the provided text *sequentially*.

        Parameters:
        text : The text to be processed for snippet replacements.

        Returns:
        The modified text after all snippets have been applied.
        """

        #TODO: Add a special handle, when dealing with multi-character trigger. 
        #TODO: Example: "^Is this a\nNew\nLine\Boss?^" (act as if \n isnt there, and those text appear in multi-line)
        #TODO: We want to make it so that the replacement becomes "--/Is this a\nNew\nLine\Boss?\---" 

        # Apply snippets sequentially over full buffer
        for snippet in self.snippets:
            text = snippet.apply(text) # Apply each snippet to the text
        return text # Return when finish processing.

    def parse_file(self, path):
        """
        Reads the content of the specified file, applies snippet replacements, and writes 
        the modified content back to the same file.
        *: This is just a special method, I made to handle file directly without having to
        fill the run.py with "with open(bla bla bla) as f" stuff.

        Parameters:
        path : The filepath to the text file to be processed.
        """
        path = Path(path) # File path
        content = path.read_text(encoding="utf-8") # Get content 
        parsed = self.parse_text(content) # For each line within the content, we wanted to apply some snippet
        path.write_text(parsed, encoding="utf-8") # Replace the File Path, with content that is already replaced due to snippets.

# ---- Controlled DSL Entry Point ----

_engine_instance = SnippetEngine() # Global instance of SnippetEngine for managing snippets

def snippet(trigger, replacement, options=""):
    """
    A *convenient* function to register a new snippet with the global SnippetEngine instance.

    Parameters:
    trigger[regex|string] : What specific character or text for a @replacement to happen? Or at least
        replacement[regex|func] : Given specific character being selected and to be changed, what is the change?
        options : Is @trigger a regex? Or a string? "regex" if it is, leave None if it is string.
    """
    _engine_instance.register(trigger, replacement, options) # Register new snippet to a new engine

def get_engine():
    """
    Get access to the global SnippetEngine instance.

    Returns:
    The global SnippetEngine instance.
    """
    return _engine_instance