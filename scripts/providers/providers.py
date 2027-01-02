#!/usr/bin/env python3
"""Manage one-file-per-provider references in catalog/providers/."""

from dataclasses import dataclass
import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
PROVIDERS_DIR = ROOT / "catalog" / "providers"
CHANGELOG = ROOT / "CHANGELOG.md"
HEADERS = ("Provider", "Base URL", "Tier", "Get key")
TIER_STATUSES = {"Free", "Paid"}
TIER_CYCLES = {
    "Once",
    "Minute",
    "Hourly",
    "Daily",
    "Weekly",
    "Monthly",
    "Yearly",
    "Mixed",
    "Unknown",
}
SECRET_PATTERN = re.compile(
    r"\b(?:sk-[A-Za-z0-9_-]{20,}|gsk_[A-Za-z0-9_-]{20,}|"
    r"gh[pousr]_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16})\b"
)


@dataclass(frozen=True)
class Provider:
    name: str
    base_url: str
    tier: str
    get_key: str


def slugify(name):
    value = name.casefold()
    value = re.sub(r"[^a-z0-9]+", "-", value).strip("-")
    if not value:
        raise ValueError(f"provider name does not produce a usable slug: {name!r}")
    return value


def split_cells(line):
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        raise ValueError(f"expected a Markdown table row: {line}")
    cells = re.split(r"(?<!\\)\|", stripped[1:-1])
    return [cell.strip().replace(r"\|", "|") for cell in cells]


def escape_cell(value):
    return " ".join(value.split()).replace("|", r"\|")


def validate_url(value, label):
    if not value or any(char.isspace() for char in value):
        raise ValueError(f"{label} must be an absolute HTTP(S) URL")
    parsed = urlsplit(value)
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"{label} must be an absolute HTTP(S) URL")
    if parsed.username or parsed.password:
        raise ValueError(f"{label} must not contain embedded credentials")


def validate_tier(value):
    parts = [part.strip() for part in value.split("—")]
    if len(parts) != 3 or not all(parts):
        raise ValueError("tier must be formatted as 'Free — <quota> — <cycle>'")
    status, _, cycle = parts
    if status not in TIER_STATUSES:
        raise ValueError("tier status must be Free or Paid")
    if cycle not in TIER_CYCLES:
        raise ValueError(
            "tier cycle must be Once, Minute, Hourly, Daily, Weekly, Monthly, "
            "Yearly, Mixed, or Unknown"
        )


def validate_app_slug(expected_slug, app_slug):
    if app_slug != expected_slug:
        raise ValueError(
            f"GitHub App slug is {app_slug!r}, not the expected {expected_slug!r}"
        )


def build_provider_commit_message(
    provider_name, action, changed_paths, bot_user_id
):
    if action not in ("added", "updated"):
        raise ValueError(f"unsupported provider action: {action}")
    verb = "add" if action == "added" else "update"
    subject = f"feat(providers): {verb} `{provider_name}` reference"
    if len(subject) > 72:
        raise ValueError("generated commit subject exceeds 72 characters")
    file_list = "\n".join(f"- {path}" for path in changed_paths)
    body = "\n".join(
        (
            "Work done",
            f"- {verb.capitalize()} the `{provider_name}` provider reference.",
            "",
            "Effect",
            "- The provider record and Unreleased changelog reflect this update.",
            "",
            "Benefits",
            "- Provider details can be maintained one record at a time.",
            "",
            "Files changed",
            file_list,
            "",
            "Co-authored-by: pascal-automation-agent[bot] "
            f"<{bot_user_id}+pascal-automation-agent[bot]@users.noreply.github.com>",
        )
    )
    return subject, body


def validate_provider(provider):
    for label, value in (
        ("provider", provider.name),
        ("Base URL", provider.base_url),
        ("tier", provider.tier),
        ("Get key URL", provider.get_key),
    ):
        if not value.strip():
            raise ValueError(f"{label} is required")
        if "\n" in value or "\r" in value:
            raise ValueError(f"{label} must be a single line")
    if any(char in provider.name for char in ("|", "`")):
        raise ValueError("provider name must not contain table pipes or backticks")
    validate_url(provider.base_url, "Base URL")
    validate_url(provider.get_key, "Get key URL")
    for value in (
        provider.name,
        provider.base_url,
        provider.tier,
        provider.get_key,
    ):
        if SECRET_PATTERN.search(value):
            raise ValueError("provider data must not contain credential-like values")
    validate_tier(provider.tier)


def provider_row(provider):
    validate_provider(provider)
    get_key_url = quote(
        provider.get_key,
        safe=":/?#[]@!$&'*,;=+-%_~",
    )
    cells = (
        escape_cell(provider.name),
        escape_cell(provider.base_url),
        escape_cell(provider.tier),
        f"[→]({get_key_url})",
    )
    return "| " + " | ".join(cells) + " |"


def render_provider(provider):
    row = provider_row(provider)
    return (
        f"# `{provider.name}`\n\n"
        "| Provider | Base URL | Tier | Get key |\n"
        "| --- | --- | --- | --- |\n"
        f"{row}\n"
    )


def parse_provider(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) != 5:
        raise ValueError(
            f"{path}: provider file must contain only an H1 and one table row"
        )
    title_match = re.fullmatch(r"# `([^`\n]+)`", lines[0])
    if not title_match:
        raise ValueError(f"{path}: H1 must be the provider name in backticks")
    if lines[1] != "":
        raise ValueError(f"{path}: expected a blank line after the H1")
    if tuple(split_cells(lines[2])) != HEADERS:
        raise ValueError(f"{path}: table header must match the fuel BYOK columns")
    divider = split_cells(lines[3])
    if len(divider) != len(HEADERS) or any(
        not re.fullmatch(r":?-{3,}:?", cell) for cell in divider
    ):
        raise ValueError(f"{path}: invalid Markdown table divider")
    row = split_cells(lines[4])
    if len(row) != len(HEADERS):
        raise ValueError(f"{path}: provider table must contain exactly four cells")
    if title_match.group(1).casefold() != row[0].casefold():
        raise ValueError(f"{path}: H1 provider name does not match the table row")
    key_match = re.fullmatch(r"\[→\]\((https?://[^)\s]+)\)", row[3])
    if not key_match:
        raise ValueError(f"{path}: Get key must be an arrow link to an HTTP(S) URL")

    provider = Provider(
        name=row[0],
        base_url=row[1],
        tier=row[2],
        get_key=key_match.group(1),
    )
    validate_provider(provider)
    return provider


def validate_catalog(directory=PROVIDERS_DIR):
    if not directory.is_dir():
        raise ValueError(f"{directory}: provider catalog directory is missing")
    paths = sorted(directory.glob("*.md"))
    if not paths:
        return 0
    names = {}
    errors = []
    for path in paths:
        try:
            provider = parse_provider(path)
            expected_name = f"{slugify(provider.name)}.md"
            if path.name != expected_name:
                raise ValueError(
                    f"{path}: filename must be {expected_name!r} for this provider"
                )
            previous = names.get(provider.name.casefold())
            if previous:
                raise ValueError(
                    f"{path}: duplicate provider name also found in {previous}"
                )
            names[provider.name.casefold()] = path
        except ValueError as exc:
            errors.append(str(exc))
    if errors:
        raise ValueError("\n".join(errors))
    return len(paths)


def append_changelog_entry(path, action, provider, relative_path):
    lines = path.read_text(encoding="utf-8").splitlines()
    unreleased = next(
        (i for i, line in enumerate(lines) if line == "## [Unreleased]"), None
    )
    if unreleased is None:
        raise ValueError(f"{path}: missing ## [Unreleased] section")
    next_release = next(
        (
            i
            for i in range(unreleased + 1, len(lines))
            if lines[i].startswith("## ")
        ),
        len(lines),
    )
    section_name = "Added" if action == "added" else "Changed"
    section_header = f"### {section_name}"
    section = next(
        (
            i
            for i in range(unreleased + 1, next_release)
            if lines[i] == section_header
        ),
        None,
    )
    verb = "Add" if action == "added" else "Update"
    entry = (
        f"- {verb} the `{provider.name}` provider reference in `{relative_path}`."
    )
    if section is None:
        lines[next_release:next_release] = ["", section_header, "", entry]
    else:
        insert_at = section + 1
        while insert_at < next_release and lines[insert_at] == "":
            insert_at += 1
        lines.insert(insert_at, entry)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def upsert_provider(
    name,
    base_url,
    tier,
    get_key,
    directory=PROVIDERS_DIR,
):
    if not directory.is_dir():
        raise ValueError(f"{directory}: provider catalog directory is missing")
    name = name.strip()
    base_url = base_url.strip()
    tier = tier.strip()
    get_key = get_key.strip()
    for field, value in (
        ("provider", name),
        ("Base URL", base_url),
        ("tier", tier),
        ("Get key URL", get_key),
    ):
        if not value or not value.strip():
            raise ValueError(f"{field} is required")

    files = sorted(directory.glob("*.md"))
    if files:
        validate_catalog(directory)
    existing = [(path, parse_provider(path)) for path in files]
    match = next(
        (item for item in existing if item[1].name.casefold() == name.casefold()),
        None,
    )
    if match:
        path, _ = match
        action = "updated"
    else:
        path = directory / f"{slugify(name)}.md"
        if path.exists():
            raise ValueError(f"{path}: filename collides with another provider")
        action = "added"
    provider = Provider(name, base_url, tier, get_key)
    content = render_provider(provider)
    if match and path.read_text(encoding="utf-8") == content:
        return "unchanged", path, False
    path.write_text(content, encoding="utf-8")
    if action == "added":
        (directory / ".gitkeep").unlink(missing_ok=True)
    return action, path, True


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("check", help="validate all provider reference files")

    upsert = subparsers.add_parser("upsert", help="add or update one provider")
    upsert.add_argument("--provider", required=True)
    upsert.add_argument("--base-url", required=True)
    upsert.add_argument("--tier", required=True)
    upsert.add_argument("--get-key", required=True)
    args = parser.parse_args(argv)

    try:
        if args.command == "check":
            count = validate_catalog()
            print(f"providers: {count} references valid")
            return 0
        action, path, changed = upsert_provider(
            args.provider,
            args.base_url,
            args.tier,
            args.get_key,
        )
        if changed:
            relative_path = path.relative_to(ROOT).as_posix()
            append_changelog_entry(CHANGELOG, action, parse_provider(path), relative_path)
        print(
            json.dumps(
                {
                    "action": action,
                    "changed": changed,
                    "provider": args.provider,
                    "slug": slugify(args.provider),
                    "path": path.relative_to(ROOT).as_posix(),
                }
            )
        )
        return 0
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
