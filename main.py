from pathlib import Path

# Planet Earth v2.0 patch note.

Path("/output/entry.txt").write_text(
    "Changed: sleep now requires a restart, an update, and remembering one embarrassing thing you said in 2014.",
    encoding="utf-8",
)
