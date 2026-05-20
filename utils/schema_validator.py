import json
from pathlib import Path

from jsonschema import validate


def load_schema(schema_name: str) -> dict:
    schema_path = Path(__file__).resolve().parents[1] / "schemas" / schema_name

    with open(schema_path, encoding="utf-8") as schema_file:
        return json.load(schema_file)


def validate_json_schema(response_json: dict, schema_name: str) -> None:
    schema = load_schema(schema_name)
    validate(instance=response_json, schema=schema)