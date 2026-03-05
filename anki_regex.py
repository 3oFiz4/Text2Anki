"""
This is the place where we configure our NoteType, and their regex classification.

Say we parse "anki_this_plz.txt", and say the content is:
```
Watashi ha {{c1::Eiithin}} desu! Demo, kimi no sai ha, {{c2::wakanai}}
```

From your observation (if you familiar with Anki), this is clearly a Cloze Type.. But... What classify as a Cloze Type?

This configuration helps with that.. By providing a set of regex pattern, that classify for Cloze Type.

Here's another list:
Basic = r"^(.*[^\n:]{1}):{2}([^\n:]{1}.*)"
> ^Usage: 3ofiz4 is::coolollol (returns) -> 3ofiz4 is (Front. F) & coolollol (Back. F)
> my modification goes this way: r"^(.*[^\n:]{1})\|{2}([^\n:]{1}.*)" (to avoid conflation between Cloze NoteType)

Basic = r"^#+(.+)\n*((?:\n(?:^[^\n#].{0,2}$|^[^\n#].{3}(?<!<!--).*))+)"
> ^Usage: 
```
# 3ofiz4 is
coolollol
```
(returns) -> 3ofiz4 is (Front. F) & coolollol (Back. F)
Basic = r"^Q: ((?:.+\n)*)\n*A: (.+(?:\n(?:^.{1,3}$|^.{4}(?<!<!--).*))*)"
> ^Usage: 
```
Q: 3ofiz4 is
A: coolollol
```
and more..

Check here: https://github.com/ObsidianToAnki/Obsidian_to_Anki/wiki/Regex
I am totally inspired to this repo! 
"""
Basic = r"^(.*[^\n:]{1})\|{2}([^\n:]{1}.*)"
Cloze = r"((?:.+\n)*(?:.*{.*)(?:\n(?:^.{1,3}$|^.{4}(?<!<!--).*))*)"

# ^Usage: 3ofiz4 is::coolollol (returns) -> 3ofiz4 is (Front. F) & coolollol (Back. F)
#TODO: Handle NoteType Variable, when NoteType in Anki has space. (python dont support space, so i think "_" may works?)
#TODO: Handle when NoteTypeRegex Classifier requires more than two lines. Only single line is supported for now! I'm sorry.
