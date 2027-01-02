#!/usr/bin/env python3
"""Parse the providers catalog and render its README Contents dropdown as HTML."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.providers.providers import HEADERS, PROVIDERS_DIR, parse_provider
from scripts.repo.readme_html import details, esc, link, table


def load_providers(catalog=PROVIDERS_DIR):
    if not catalog.is_dir():
        return []
    providers = [parse_provider(path) for path in sorted(catalog.glob("*.md"))]
    providers.sort(key=lambda provider: provider.name.casefold())
    return providers


def render_details_html(catalog=PROVIDERS_DIR):
    providers = load_providers(catalog)
    rows = [
        [
            esc(provider.name),
            link(provider.base_url),
            esc(provider.tier),
            link(provider.get_key, "→"),
        ]
        for provider in providers
    ]
    return details("#", table(HEADERS, rows))