from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import Issue, Option, Stakeholder


class ConfigError(ValueError):
    pass


def _require_mapping(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ConfigError(f"{label} must be an object")
    return value


def load_config(path: str | Path) -> tuple[list[Stakeholder], list[Issue]]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    data = _require_mapping(raw, "config")

    stakeholders_raw = data.get("stakeholders")
    issues_raw = data.get("issues")
    if not isinstance(stakeholders_raw, list) or not stakeholders_raw:
        raise ConfigError("config.stakeholders must be a non-empty list")
    if not isinstance(issues_raw, list) or not issues_raw:
        raise ConfigError("config.issues must be a non-empty list")

    stakeholders: list[Stakeholder] = []
    for index, item in enumerate(stakeholders_raw):
        item = _require_mapping(item, f"stakeholders[{index}]")
        weights = item.get("weights")
        if not isinstance(weights, dict) or not weights:
            raise ConfigError(f"stakeholders[{index}].weights must be a non-empty object")
        stakeholders.append(
            Stakeholder(
                name=str(item["name"]),
                weights={str(k): float(v) for k, v in weights.items()},
                veto_threshold=float(item.get("veto_threshold", 50.0)),
                description=str(item.get("description", "")),
            )
        )

    issues: list[Issue] = []
    for issue_index, item in enumerate(issues_raw):
        item = _require_mapping(item, f"issues[{issue_index}]")
        options_raw = item.get("options")
        if not isinstance(options_raw, list) or not options_raw:
            raise ConfigError(f"issues[{issue_index}].options must be a non-empty list")
        options: list[Option] = []
        for option_index, option_raw in enumerate(options_raw):
            option_raw = _require_mapping(option_raw, f"issues[{issue_index}].options[{option_index}]")
            effects = option_raw.get("effects")
            if not isinstance(effects, dict):
                raise ConfigError(
                    f"issues[{issue_index}].options[{option_index}].effects must be an object"
                )
            options.append(
                Option(
                    name=str(option_raw["name"]),
                    effects={str(k): float(v) for k, v in effects.items()},
                    cost=float(option_raw.get("cost", 0.0)),
                    metadata=dict(option_raw.get("metadata", {})),
                )
            )
        issues.append(Issue(name=str(item["name"]), options=options))

    return stakeholders, issues
