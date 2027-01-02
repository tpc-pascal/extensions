#!/usr/bin/env python3
"""Run the provider upsert workflow, validate it, and open an auto-merge PR."""

import json
import os
import subprocess
import sys

from providers import (
    ROOT,
    Provider,
    build_provider_commit_message,
    slugify,
    validate_app_slug,
    validate_provider,
)

APP_SLUG = "pascal-automation-agent"


def run(command, *, capture=False, check=True):
    result = subprocess.run(
        command,
        cwd=ROOT,
        check=False,
        capture_output=capture,
        text=True,
    )
    if check and result.returncode:
        if result.stderr:
            sys.stderr.write(result.stderr)
        raise RuntimeError(
            f"command failed with exit code {result.returncode}: {command[0]}"
        )
    return result


def required_input(name):
    value = os.environ.get(name, "").strip()
    if not value:
        raise ValueError(f"{name} is required")
    return value


def verify_app_token(app_slug):
    validate_app_slug(APP_SLUG, app_slug)
    bot_user_id = run(
        ["gh", "api", f"/users/{APP_SLUG}[bot]", "--jq", ".id"],
        capture=True,
    ).stdout.strip()
    if not bot_user_id.isdigit():
        raise ValueError("could not resolve the Pascal Automation Agent bot user ID")
    return bot_user_id


def prepare_branch(branch):
    result = run(
        [
            "gh",
            "pr",
            "list",
            "--head",
            branch,
            "--state",
            "open",
            "--json",
            "number",
            "--jq",
            ".[0].number // empty",
        ],
        capture=True,
    )
    pull_request = result.stdout.strip()
    if pull_request:
        run(["gh", "pr", "checkout", pull_request])
        return

    remote_branch = run(
        ["git", "ls-remote", "--exit-code", "origin", f"refs/heads/{branch}"],
        capture=True,
        check=False,
    )
    if remote_branch.returncode == 0:
        run(["git", "fetch", "origin", branch])
        run(
            [
                "git",
                "switch",
                "--track",
                "--create",
                branch,
                f"origin/{branch}",
            ]
        )
    elif remote_branch.returncode == 2:
        run(["git", "switch", "--create", branch, "origin/main"])
    else:
        raise RuntimeError(
            "could not check for an existing provider branch: "
            f"{remote_branch.stderr.strip()}"
        )


def main():
    token = os.environ.get("GH_TOKEN", "").strip()
    if not token:
        raise ValueError("GH_TOKEN is required for the app-authenticated workflow")
    app_slug = required_input("APP_SLUG")
    bot_user_id = verify_app_token(app_slug)

    provider_name = required_input("PROVIDER")
    base_url = required_input("BASE_URL")
    tier = required_input("TIER")
    get_key = required_input("GET_KEY")

    validate_provider(Provider(provider_name, base_url, tier, get_key))
    slug = slugify(provider_name)
    branch = f"providers/{slug}"
    prepare_branch(branch)
    had_gitkeep = (ROOT / "catalog" / "providers" / ".gitkeep").is_file()

    args = [
        sys.executable,
        "scripts/providers/providers.py",
        "upsert",
        "--provider",
        provider_name,
        "--base-url",
        base_url,
        "--tier",
        tier,
        "--get-key",
        get_key,
    ]
    result = run(args, capture=True, check=False)
    if result.returncode:
        sys.stderr.write(result.stderr)
        return result.returncode
    change = json.loads(result.stdout)
    if not change["changed"]:
        print("Provider data already matches; no pull request changes were made.")
        return 0

    run([sys.executable, "scripts/repo/catalog_counts.py", "--update"])
    run([sys.executable, "scripts/repo/readme_providers.py", "--update"])
    run([sys.executable, "-m", "unittest", "tests.providers.test_providers"])
    run([sys.executable, "scripts/repo/check.py"])

    provider_path = change["path"]
    readme_changed = bool(
        run(
            ["git", "diff", "--name-only", "--", "README.md"],
            capture=True,
        ).stdout.strip()
    )
    run(["git", "config", "user.name", f"{APP_SLUG}[bot]"])
    run(
        [
            "git",
            "config",
            "user.email",
            f"{bot_user_id}+{APP_SLUG}[bot]@users.noreply.github.com",
        ]
    )
    run(["git", "add", "-A", "--", "catalog/providers", "CHANGELOG.md"])
    if readme_changed:
        run(["git", "add", "--", "README.md"])
    changed_paths = run(
        ["git", "diff", "--cached", "--name-only"],
        capture=True,
    ).stdout.splitlines()
    expected_paths = [provider_path, "CHANGELOG.md"]
    if had_gitkeep:
        expected_paths.append("catalog/providers/.gitkeep")
    if readme_changed:
        expected_paths.append("README.md")
    expected_paths.sort()
    if sorted(changed_paths) != expected_paths:
        raise RuntimeError(
            "unexpected staged paths; expected "
            f"{expected_paths}, found {sorted(changed_paths)}"
        )

    subject, body = build_provider_commit_message(
        provider_name,
        change["action"],
        changed_paths,
        bot_user_id,
    )
    run(["git", "commit", "-m", subject, "-m", body])
    run(["git", "push", "--set-upstream", "origin", branch])

    pull_request = run(
        [
            "gh",
            "pr",
            "list",
            "--head",
            branch,
            "--state",
            "open",
            "--json",
            "number",
            "--jq",
            ".[0].number // empty",
        ],
        capture=True,
    ).stdout.strip()
    if not pull_request:
        url = run(
            [
                "gh",
                "pr",
                "create",
                "--head",
                branch,
                "--base",
                "main",
                "--title",
                subject,
                "--body",
                body,
            ],
            capture=True,
        ).stdout.strip()
        pull_request = run(
            ["gh", "pr", "view", url, "--json", "number", "--jq", ".number"],
            capture=True,
        ).stdout.strip()

    run(
        [
            "gh",
            "pr",
            "merge",
            pull_request,
            "--squash",
            "--subject",
            subject,
            "--body",
            body,
        ]
    )
    print(f"Squash-merged provider pull request #{pull_request}.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(1)
