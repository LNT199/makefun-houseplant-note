"""Print the entry text and write it to /output/entry.txt when possible."""

ENTRY = "You left 'back Sunday, don't die lol' nine days ago — I kept the note perfectly, it's only the leaves I couldn't keep."

print(ENTRY)
try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(ENTRY)
except OSError:
    pass
