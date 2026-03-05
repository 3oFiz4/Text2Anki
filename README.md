# Text2Anki (under development)

A simple and yet helpful tool to export text to anki.
This tool is _VERY_ helpful. Imagine you already pour some materials in your text, but then you _forget_ or _not wanting to manually_ add each material again from the text to Anki.. which is tiresome... _brutally_
That is why, this tool exist. Which can automate any of your material, let that be neurology, mathematics, psychology, etc into a comprehensive manner Anki deck.

I personally found this tool very helpful. Since I myself study a lot of subjects, psychology, philosophy, mathematics, economy, and DSA. And especially in lecture, where you need to follow your professor. That's why you ended up texting fast too. But in the end, say you want to export them to Anki. I can just use this tool.

You may found no help in using this tool, especially if you have no idea what is Anki about. If this is the case, please feel free head to this [link](https://github.com/ankitects/anki)

## Instructions:

1. Prepare your text or document, where material is inside. (not available due to development)
2. Within the document, go to the first line, add two spacse so there is a gap between your material. And add this: `TARGET DECK: @your_anki_deck`, and then save.
3. You may have to do some modification of regexp in `anki_regex.py`, or directly to the document.
4. Then on your terminal run `python run.py [your_document_name]`.
5. Do whatever the terminal says, and always check the materials in the terminal.
6. Done, and check your Anki.
