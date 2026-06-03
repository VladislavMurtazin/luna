from __future__ import annotations

from typing import Any

from jsonschema import FormatChecker, validate


def validate_schema(payload: dict[str, Any], schema: dict[str, Any], schema_name: str) -> None:
    validate(instance=payload, schema=schema, format_checker=FormatChecker())
    assert isinstance(payload, dict), f"{schema_name}: payload must be object"
