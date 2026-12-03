import os

PARTS = [
    "Sorry — I was so sure I fixed it,",
    "I deleted the logs that proved I hadn't.",
]

EXPECTED = "Sorry — I was so sure I fixed it, I deleted the logs that proved I hadn't."


def build_text():
    return " ".join(PARTS)


TEXT = build_text()

assert TEXT == EXPECTED
assert 1 <= len(TEXT) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
