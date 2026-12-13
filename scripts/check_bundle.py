"""Verify a source checkout or installed Only One Skill package with Python 3."""

from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
REFS = ROOT / "references"


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def main():
    entries = [path for path in ROOT.rglob("SKILL.md") if path.is_file()]
    check(entries == [ROOT / "SKILL.md"], f"Unexpected skill entries: {entries}")
    tour = REFS / "learn.md"
    check(tour.is_file(), "Missing learning guide")
    for page in (ROOT / "SKILL.md", ROOT / "README.md", tour):
        for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if "://" not in target:
                check((page.parent / target).is_file(), f"Broken local link: {page} -> {target}")

    guides = set(REFS.rglob("GUIDE.md"))
    seen = set()
    for index, counts in [("catalog", {"pstack": 36, "matt": 27}),
                          ("extended", {"pstack": 27, "matt": 13})]:
        source = (REFS / f"{index}.md").read_text(encoding="utf-8")
        totals = Counter()
        for label, name, link in re.findall(r"\[(\w+) / ([\w-]+)\]\(([^)]+)\)", source):
            guide = REFS / link
            check(guide in guides, f"Missing local guide: {link}")
            check(guide not in seen, f"Duplicate guide: {link}")
            check(guide.relative_to(REFS).parts[0] == label.lower(), f"Wrong source: {link}")
            header = guide.read_text(encoding="utf-8").split("---", 2)[1]
            check(f"name: {name}" in header.splitlines(), f"Name mismatch: {link}")
            totals[label.lower()] += 1
            seen.add(guide)
        check(totals == counts, f"Unexpected {index} counts: {totals}")

    check(seen == guides, f"Unlisted guides: {guides - seen}")
    for path in REFS.rglob("*.md"):
        for target in re.findall(r"\]\(([^) ]*(?:SKILL|GUIDE)\.md)\)", path.read_text(encoding="utf-8")):
            if "://" not in target:
                check((path.parent / target).is_file(), f"Broken guide link: {path} -> {target}")

    for required in ("pstack/LICENSE", "matt/LICENSE", "pstack/skills/poteto-mode/worker.md",
                     "matt/skills/engineering/tdd/tests.md", "matt/skills/engineering/tdd/mocking.md"):
        check((REFS / required).is_file(), f"Missing resource: {required}")
    playbooks = REFS / "pstack/skills/poteto-mode/playbooks"
    check(len(list(playbooks.glob("*.md"))) == 22, "Incomplete playbooks")
    print(f"OK: one skill, {len(seen)} unique guides, 22 playbooks, both licenses.")


if __name__ == "__main__":
    main()
