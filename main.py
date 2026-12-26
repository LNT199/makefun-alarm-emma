"""Print the alarm clock's excuse and save it when the output path is writable."""

entry = "Mark, you snoozed 6:00, 6:09, 6:18, so I answered your boss Priya's text — 'Friday, bring someone' — with 'Emma.' Emma just asked what to wear."
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
