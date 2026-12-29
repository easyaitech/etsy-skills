"""Resolve a store-specific Etsy brand config from a local shared directory."""

from __future__ import annotations

from dataclasses import dataclass
import re
from pathlib import Path


def normalize_token(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def split_backtick_values(value: str) -> list[str]:
    matches = re.findall(r"`([^`]+)`", value)
    if matches:
        return [m.strip() for m in matches if m.strip()]
    return [part.strip() for part in value.split(",") if part.strip()]


@dataclass(frozen=True)
class BrandConfig:
    path: Path
    store_key: str | None
    tokens: tuple[str, ...]


def parse_brand_config(path: Path) -> BrandConfig:
    store_key = None
    tokens: list[str] = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line.startswith("- `"):
            continue
        match = re.match(r"- `([^`]+)`: ?(.*)", line)
        if not match:
            continue
        key, value = match.groups()
        values = split_backtick_values(value)
        if key == "store_key" and values:
            store_key = values[0]
            tokens.extend(values[:1])
        elif key in {"store_names", "store_aliases"}:
            tokens.extend(values)
    stem = path.name.removesuffix(".md")
    if stem.endswith("-etsy-brand-config"):
        tokens.append(stem.removesuffix("-etsy-brand-config"))
    normalized = tuple(dict.fromkeys(normalize_token(token) for token in tokens if normalize_token(token)))
    return BrandConfig(path=path, store_key=store_key, tokens=normalized)


def matches_store(config: BrandConfig, store_identities: list[str]) -> bool:
    identities = {normalize_token(item) for item in store_identities if normalize_token(item)}
    return bool(identities) and any(token in identities for token in config.tokens)


def candidate_configs(shared_dir: Path) -> list[Path]:
    return sorted(
        path for path in shared_dir.glob("*-etsy-brand-config.md")
        if path.name != "etsy-brand-config.md"
    )


def shared_dir_from_skill_entry(skill_entry: Path) -> Path:
    resolved = skill_entry.resolve()
    skill_dir = resolved if resolved.is_dir() else resolved.parent
    return skill_dir.parent / "shared"


def resolve_brand_config(shared_dir: Path, store_identities: list[str], explicit_path: Path | None = None):
    identities = [item for item in store_identities if normalize_token(item)]
    if not identities:
        return None, "unknown-store"

    if explicit_path is not None:
        config = parse_brand_config(explicit_path)
        return (config, "explicit-match") if matches_store(config, identities) else (None, "explicit-mismatch")

    matches = [parse_brand_config(path) for path in candidate_configs(shared_dir) if matches_store(parse_brand_config(path), identities)]
    if not matches:
        return None, "no-match"
    if len(matches) > 1:
        return None, "ambiguous"
    return matches[0], "auto-match"
