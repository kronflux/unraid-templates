#!/usr/bin/env python3
"""Validate the Unraid templates, their logos and the Community Apps profile.

Every template must parse, carry the fields Community Apps requires, point its
TemplateURL at its own raw GitHub URL and point its Icon at a logo stored in
images/. Exits 1 and prints one "path: problem" line per failure.
"""
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

RAW_BASE = "https://raw.githubusercontent.com/kronflux/unraid-templates/main/"
IMAGES_BASE = RAW_BASE + "images/"


def text(root: ET.Element, tag: str) -> str:
    node = root.find(tag)
    return (node.text or "").strip() if node is not None else ""


def check_icon(root_dir: Path, label: str, icon: str) -> list[str]:
    if not icon.startswith(IMAGES_BASE):
        return [f"{label}: Icon must start with {IMAGES_BASE}, found {icon!r}"]
    if not (root_dir / "images" / icon[len(IMAGES_BASE):]).is_file():
        return [f"{label}: Icon names a file missing from images/: {icon}"]
    return []


def parse(path: Path, label: str, root_tag: str) -> tuple[ET.Element | None, list[str]]:
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as error:
        return None, [f"{label}: not well-formed XML: {error}"]
    if root.tag != root_tag:
        return None, [f"{label}: root element must be <{root_tag}>, found <{root.tag}>"]
    return root, []


def check_template(root_dir: Path, path: Path) -> list[str]:
    label = path.relative_to(root_dir).as_posix()
    root, problems = parse(path, label, "Container")
    if root is None:
        return problems
    for tag in ("Name", "Repository"):
        if not text(root, tag):
            problems.append(f"{label}: <{tag}> is missing or empty")
    if not (text(root, "Support") or text(root, "Project")):
        problems.append(f"{label}: needs <Support> or <Project>")
    expected = RAW_BASE + label
    if text(root, "TemplateURL") != expected:
        problems.append(f"{label}: TemplateURL must be {expected}, found {text(root, 'TemplateURL')!r}")
    problems += check_icon(root_dir, label, text(root, "Icon"))
    return problems


def check_profile(root_dir: Path) -> list[str]:
    path = root_dir / "ca_profile.xml"
    if not path.is_file():
        return []
    root, problems = parse(path, "ca_profile.xml", "CommunityApplications")
    if root is None:
        return problems
    if not text(root, "Profile"):
        problems.append("ca_profile.xml: <Profile> is missing or empty")
    if text(root, "Icon"):
        problems += check_icon(root_dir, "ca_profile.xml", text(root, "Icon"))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    root_dir = parser.parse_args().root.resolve()

    templates = sorted((root_dir / "templates").glob("*.xml"))
    problems = [] if templates else ["templates/: no templates found"]
    for path in templates:
        problems += check_template(root_dir, path)
    problems += check_profile(root_dir)

    for problem in problems:
        print(problem)
    if not problems:
        print(f"ok: {len(templates)} template(s) checked")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
