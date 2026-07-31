import argparse
import json
from pathlib import Path


def typ(v):
    if isinstance(v, bool):
        return "boolean"
    if isinstance(v, int) and not isinstance(v, bool):
        return "integer"
    if isinstance(v, float):
        return "number"
    if isinstance(v, str):
        return "string"
    if isinstance(v, list):
        return "array"
    if isinstance(v, dict):
        return "object"
    if v is None:
        return "null"
    return "unknown"


def merge_schema(values):
    ts = sorted({typ(v) for v in values})
    schema = {"type": ts[0] if len(ts) == 1 else ts}
    if "object" in ts:
        keys = sorted({k for v in values if isinstance(v, dict) for k in v})
        schema["properties"] = {k: merge_schema([v[k] for v in values if isinstance(v, dict) and k in v]) for k in keys}
        schema["required"] = [k for k in keys if all(isinstance(v, dict) and k in v for v in values)]
    if "array" in ts:
        items = [i for v in values if isinstance(v, list) for i in v]
        schema["items"] = merge_schema(items) if items else {}
    return schema


def load_samples(path):
    text = Path(path).read_text(encoding="utf-8").strip()
    if not text:
        return []
    try:
        data = json.loads(text)
        return data if isinstance(data, list) else [data]
    except json.JSONDecodeError:
        return [json.loads(line) for line in text.splitlines() if line.strip()]


def _type_names(schema_type):
    return schema_type if isinstance(schema_type, list) else [schema_type]


def contract_rows(schema, path="$"):
    rows = [{"path": path, "type": schema.get("type", "unknown"), "required": True}]
    if "object" in _type_names(schema.get("type", [])):
        required = set(schema.get("required", []))
        for key, child in schema.get("properties", {}).items():
            child_path = f"{path}.{key}" if path != "$" else f"$.{key}"
            for row in contract_rows(child, child_path):
                if row["path"] == child_path:
                    row["required"] = key in required
                rows.append(row)
    if "array" in _type_names(schema.get("type", [])) and schema.get("items"):
        rows.extend(contract_rows(schema["items"], f"{path}[]"))
    return rows


def render_markdown(schema):
    lines = ["# CLI Output Contract", "", "| Path | Type | Required |", "| --- | --- | --- |"]
    for row in contract_rows(schema):
        required = "yes" if row["required"] else "no"
        type_name = row["type"] if isinstance(row["type"], str) else " | ".join(row["type"])
        lines.append(f"| `{row['path']}` | `{type_name}` | {required} |")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="Mine JSON CLI output examples into a contract")
    p.add_argument("samples")
    p.add_argument("--format", choices=("json", "markdown"), default="json")
    a = p.parse_args(argv)
    schema = merge_schema(load_samples(a.samples))
    if a.format == "markdown":
        print(render_markdown(schema))
    else:
        print(json.dumps(schema, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
