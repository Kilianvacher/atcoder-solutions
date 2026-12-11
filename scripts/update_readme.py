from pathlib import Path
from collections import Counter
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"

categories = ["ABS", "ABC", "ARC", "AGC", "Other"]
solutions = []

# Exceptions for non-standard AtCoder task IDs
task_overrides = {}

# Find solutions
for category in categories:

    folder = ROOT / category

    if not folder.exists():
        continue

    for file in folder.glob("*/*.cpp"):

        contest = file.parent.name

        match = re.fullmatch(
            r"([A-Za-z0-9_]+)-(.+)\.cpp",
            file.name
        )

        if not match:
            continue

        index, name = match.groups()

        contest_id = contest.lower()

        if category in ("Other", "ABS"):
            task_id = index.lower()
        else:
            task_id = task_overrides.get(
                (contest, index),
                f"{contest_id}_{index.lower()}"
            )

        solutions.append({
            "category": "ABS" if contest.lower() == "abs" else category,
            "contest": contest,
            "index": index,
            "name": name.replace("-", " "),
            "url": (
                f"https://atcoder.jp/contests/"
                f"{contest_id}/tasks/{task_id}"
            ),
            "path": quote(
                file.relative_to(ROOT).as_posix()
            )
        })

# Sort solutions
solutions.sort(key=lambda s: (
    categories.index(s["category"]),
    s["contest"],
    s["index"]
))

# Calculate statistics
total = len(solutions)

counts = Counter(
    s["category"] for s in solutions
)

# Generate progress section
progress = [
    "## 📊 Contest Progress",
    "",
    "| Contest | Problems solved |",
    "|---|---:|",
    f"| Beginners Selection (ABS) | {counts['ABS']} |",
    f"| Beginner Contest (ABC) | {counts['ABC']} |",
    f"| Regular Contest (ARC) | {counts['ARC']} |",
    f"| Grand Contest (AGC) | {counts['AGC']} |",
    f"| Other | {counts['Other']} |",
    f"| **Total** | **{total}** |",
    "",
    "### Contest Distribution",
    "",
    "| Category | Solved | Distribution |",
    "|---|---:|---|"
]

for category in categories:

    count = counts[category]

    size = round(count / total * 20) if total else 0

    bar = "█" * max(1, size) if count else "—"

    progress.append(
        f"| {category} | {count} | {bar} |"
    )

# Generate solutions table
table = [
    "## 📂 Solutions",
    "",
    "| Contest | Problem | Solution | Status |",
    "|---|---|---|---|"
]

for s in solutions:

    table.append(
        f"| {s['contest']} "
        f"| [{s['index']} - {s['name']}]({s['url']}) "
        f"| [C++]({s['path']}) "
        f"| ✅ AC |"
    )

# Replace README sections
def replace_section(text, heading, content):

    pattern = (
        rf"^## {re.escape(heading)}\n"
        rf".*?(?=^## |\Z)"
    )

    result, count = re.subn(
        pattern,
        lambda _: "\n".join(content) + "\n\n",
        text,
        flags=re.MULTILINE | re.DOTALL
    )

    if count != 1:
        raise ValueError(
            f"README section not found: {heading}"
        )

    return result

readme = README.read_text(encoding="utf-8")

readme = replace_section(
    readme, "📊 Contest Progress", progress
)

readme = replace_section(
    readme, "📂 Solutions", table
)

README.write_text(readme, encoding="utf-8")

print(f"README updated successfully! {total} problems solved.")