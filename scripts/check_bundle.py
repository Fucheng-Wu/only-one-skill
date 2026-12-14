"""Verify a source checkout or installed Only One Skill package with Python 3."""

from pathlib import Path
import re

ENTRY = re.compile(r"\[(pstack|Matt) / ([\w-]+)\]\(([^)]+)\)")


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def index_for(path):
    if path.parts[:2] == ("pstack", "skills"):
        return "extended" if path.parent.name.startswith("principle-") else "catalog"
    if path.parts[:3] in (("matt", "skills", "engineering"), ("matt", "skills", "productivity")):
        return "catalog"
    return "extended"


def validate(root):
    refs = root / "references"
    entries = [path for path in root.rglob("SKILL.md") if path.is_file()]
    check(entries == [root / "SKILL.md"], f"Unexpected skill entries: {entries}")
    tour = refs / "learn.md"
    check(tour.is_file(), "Missing learning guide")
    for page in (root / "SKILL.md", root / "README.md", tour):
        for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if "://" not in target:
                check((page.parent / target).is_file(), f"Broken local link: {page} -> {target}")

    guides = set(refs.rglob("GUIDE.md"))
    seen = set()
    names = set()
    for index in ("catalog", "extended"):
        source = (refs / f"{index}.md").read_text(encoding="utf-8")
        for label, name, link in ENTRY.findall(source):
            guide = refs / link
            check(guide in guides, f"Missing local guide: {link}")
            check((label, name) not in names, f"Duplicate skill: {label} / {name}")
            names.add((label, name))
            relative = guide.relative_to(refs)
            check(relative.parts[0] == label.lower(), f"Wrong source: {link}")
            check(index_for(relative) == index, f"Wrong index: {link}")
            header = guide.read_text(encoding="utf-8").split("---", 2)[1]
            check(f"name: {name}" in header.splitlines(), f"Name mismatch: {link}")
            seen.add(guide)

    check(seen == guides, f"Unlisted guides: {guides - seen}")
    for path in refs.rglob("*.md"):
        for target in re.findall(r"\]\(([^) ]*(?:SKILL|GUIDE)\.md)\)", path.read_text(encoding="utf-8")):
            if "://" not in target:
                check((path.parent / target).is_file(), f"Broken guide link: {path} -> {target}")

    for required in ("pstack/LICENSE", "matt/LICENSE", "pstack/skills/poteto-mode/worker.md",
                     "matt/skills/engineering/tdd/tests.md", "matt/skills/engineering/tdd/mocking.md"):
        check((refs / required).is_file(), f"Missing resource: {required}")
    playbooks = refs / "pstack/skills/poteto-mode/playbooks"
    count = len(list(playbooks.glob("*.md")))
    check(count > 0, "Missing playbooks")
    print(f"OK: one skill, {len(seen)} unique guides, {count} playbooks, both licenses.")


if __name__ == "__main__":
    validate(Path(__file__).resolve().parents[1])
