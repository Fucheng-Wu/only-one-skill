"""Build and validate a fresh bundle outside the checkout. Requires Git and PyYAML."""

import argparse
import io
from pathlib import Path
import re
import shutil
import subprocess
import tarfile
import tempfile

import yaml

from check_bundle import ENTRY, check, index_for, validate

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "pstack": "https://github.com/cursor/plugins",
    "matt": "https://github.com/mattpocock/skills",
}
PSTACK_FILES = ("skills", "automations", "agents", "docs", "README.md", "LICENSE")
EXTRA_SECTIONS = {
    "pstack/skills": "pstack 工程原则",
    "pstack/automations": "pstack Benny",
    "matt/skills/in-progress": "Matt 实验技能",
    "matt/skills/misc": "Matt 冻结维护",
}


def adapt_markdown(source, path, text):
    # Only rewrite bundled links. Instructions for generating a user's SKILL.md stay intact.
    text = re.sub(r"\]\((?:\./)?SKILL\.md\)", "](GUIDE.md)", text)
    if source == "pstack":
        text = re.sub(r"((?:\.\./|\./skills/|\.\./\.\./skills/)[\w<>-]+/)SKILL\.md",
                      r"\1GUIDE.md", text)
        text = text.replace("skills/poteto-mode/SKILL.md", "skills/poteto-mode/GUIDE.md")
        text = text.replace("<pstack>/skills/<name>/SKILL.md", "<pstack>/skills/<name>/GUIDE.md")
        if path.startswith(("agents/", "automations/")) or path in (
            "skills/typescript-best-practices/references/patterns.md", "skills/poteto-mode/SKILL.md"
        ):
            text = text.replace("SKILL.md", "GUIDE.md")
    elif path.endswith(("/chief-of-staff/SKILL.md", "/ask-matt/SKILL.md")):
        text = text.replace("SKILL.md", "GUIDE.md")
        text = re.sub(r"\.\./(retro|to-spec|to-tickets|implement-spec)/GUIDE\.md",
                      r"../../engineering/\1/GUIDE.md", text)
    return text


def export(source, checkout, destination):
    paths = ["pstack/" + name for name in PSTACK_FILES] if source == "pstack" else ["skills", "LICENSE"]
    git = ["git", "-C", str(checkout), "-c", "core.autocrlf=false"]
    sha = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
    data = subprocess.check_output([*git, "archive", sha, "--", *paths])
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for item in archive:
            if item.isdir():
                continue
            check(item.isfile(), f"Unsupported archive entry: {item.name}")
            path = item.name.removeprefix("pstack/")
            if path.endswith("/agents/openai.yaml") or re.fullmatch(r"skills/[^/]+/README.md", path):
                continue
            target = destination / path
            check(target.resolve().is_relative_to(destination) and ".git" not in target.parts,
                  f"Unexpected archive path: {path}")
            if target.name == "SKILL.md":
                target = target.with_name("GUIDE.md")
            check(not target.exists(), f"Duplicate output: {target}")
            raw = archive.extractfile(item).read()
            if target.suffix == ".md":
                raw = adapt_markdown(source, path, raw.decode("utf-8")).encode("utf-8")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(raw)
            target.chmod(item.mode & 0o755)
    license_file = ROOT / "references" / source / "LICENSE"
    check((destination / "LICENSE").read_text(encoding="utf-8") == license_file.read_text(encoding="utf-8"),
          f"{source} license changed. Review redistribution terms before updating.")
    return sha


def skills(refs):
    result = {}
    for guide in sorted(refs.rglob("GUIDE.md")):
        path = guide.relative_to(refs)
        meta = yaml.safe_load(guide.read_text(encoding="utf-8").split("---", 2)[1])
        name = meta["name"]
        check(re.fullmatch(r"[a-z0-9-]+", name) and guide.parent.name == name, f"Check name: {path}")
        key = (path.parts[0], name)
        check(key not in result, f"Duplicate skill: {key}")
        result[key] = (path, " ".join(meta["description"].split()))
    return result


def update_indexes(refs, old, new):
    # Keep hand-edited categories and translations when their source description still applies.
    sections = {}
    placed = set()
    for index in ("catalog", "extended"):
        lines = (ROOT / "references" / f"{index}.md").read_text(encoding="utf-8").splitlines()
        for line in lines:
            if line.startswith("## "):
                group = (index, line)
                sections[group] = []
            match = ENTRY.search(line)
            if not match:
                continue
            label, name, _ = match.groups()
            key = (label.lower(), name)
            if key not in new or new[key][0] != old[key][0]:
                continue
            if old[key][1] != new[key][1]:
                line = line[:match.end()] + "　" + new[key][1]
            sections[group].append(line)
            placed.add(key)

    for key in sorted(new.keys() - placed):
        path, description = new[key]
        source, name = key
        label = "Matt" if source == "matt" else "pstack"
        index = index_for(path)
        title = "新增技能"
        if index == "extended":
            title = next((heading for prefix, heading in EXTRA_SECTIONS.items()
                          if path.is_relative_to(prefix)), "其他上游技能（待分类）")
        group = next((k for k in sections if k[0] == index and k[1].startswith("## " + title)),
                     (index, "## " + title))
        sections.setdefault(group, []).append(f"- [{label} / {name}]({path.as_posix()})　{description}")

    for index in ("catalog", "extended"):
        output = refs / f"{index}.md"
        title = (ROOT / "references" / output.name).read_text(encoding="utf-8").splitlines()[0]
        lines = [title]
        for (bucket, heading), rows in sections.items():
            if bucket == index and rows:
                lines.extend(["", heading, "", *rows])
        output.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")


def changed(source, output):
    # Ignore commits outside the imported subtrees, e.g. other Cursor plugins.
    result = subprocess.run(["git", "-c", "core.safecrlf=false", "diff", "--no-index", "--quiet", "--ignore-cr-at-eol",
                             str(ROOT / "references" / source), str(output / "references" / source)])
    check(result.returncode in (0, 1), f"Cannot compare {source}")
    return result.returncode == 1


def build(output, checkouts):
    refs = output / "references"
    output.mkdir()
    for name in ("LICENSE", "SKILL.md"):
        shutil.copyfile(ROOT / name, output / name)
    refs.mkdir()
    shutil.copyfile(ROOT / "references/learn.md", refs / "learn.md")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for source, url in SOURCES.items():
        sha = export(source, checkouts[source], refs / source)
        print(f"- [{source} main]({url}/commit/{sha}) `{sha[:10]}`")
        if changed(source, output):
            pattern = re.escape(url + "/tree/") + "[a-f0-9]{40}"
            readme, count = re.subn(pattern, url + "/tree/" + sha, readme)
            check(count == 1, f"Missing or duplicate source link: {source}")

    old = skills(ROOT / "references")
    new = skills(refs)
    update_indexes(refs, old, new)
    for index in ("catalog", "extended"):
        count = sum(index_for(path) == index for path, _ in new.values())
        readme, matches = re.subn(rf"(\(references/{index}\.md\) \| )\d+", rf"\g<1>{count}", readme)
        check(matches == 1, f"Missing README count for {index}")
    (output / "README.md").write_text(readme, encoding="utf-8", newline="\n")
    validate(output)
    modified = []
    for key in old.keys() & new.keys():
        before = ROOT / "references" / old[key][0]
        after = refs / new[key][0]
        if old[key][0] != new[key][0] or before.read_text(encoding="utf-8") != after.read_text(encoding="utf-8"):
            modified.append(key)
    for title, keys in (("新增", new.keys() - old.keys()), ("移除", old.keys() - new.keys()),
                        ("指南内容或路径变化", modified)):
        print(f"- {title} ({len(keys)})", ", ".join(f"`{s}/{n}`" for s, n in sorted(keys)))
    print()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New staging directory outside the repository")
    output = parser.parse_args().output.resolve()
    check(not output.is_relative_to(ROOT), "Stage outside the repository")
    with tempfile.TemporaryDirectory() as temp:
        checkouts = {}
        for source, url in SOURCES.items():
            checkout = Path(temp) / source
            subprocess.run(["git", "clone", "--depth=1", "--branch=main", "--no-checkout",
                            url + ".git", str(checkout)], check=True)
            checkouts[source] = checkout
        build(output, checkouts)


if __name__ == "__main__":
    main()
