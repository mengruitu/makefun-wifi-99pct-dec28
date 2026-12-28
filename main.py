LINE = "I dropped the connection at 99% because the final packet listed “reply-all” as its emergency contact."

from pathlib import Path

output = Path("/output")
if output.is_dir():
    (output / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
