from utils.snippet_engine import snippet # loader func

# ! Basic Snippet Template
# trigger = Defines what specific character to run the replacement?
# replacement = Given @trigger is True, what the replacement of @trigger should be?
snippet(
    trigger="@a",
    replacement="alpha",
    options="regex"
)

# ! Complex Snippet Template
# Similar to "Basic Snippet Template", although a code can be triggered in replacement, by defer to a function.
def identity_matrix(match):
    n = int(match.group(1))
    rows = []

    for j in range(n):
        rows.append(
            " & ".join(
                "1" if i == j else "0"
                for i in range(n)
            )
        )

    body = " \\\\\n".join(rows)
    return f"\\begin{{pmatrix}}\n{body}\n\\end{{pmatrix}}"
snippet(
    trigger=r"iden(\d+)",
    replacement=identity_matrix,
    options="regex"
)