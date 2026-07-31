# cli-output-json-schema-contract-miner-20260731

Mine example JSON CLI outputs into a lightweight schema and contract checklist.

## Pain Point
Agent-driven automation breaks when CLI JSON output changes, yet many small tools have examples but no explicit output contract.

## Why Now
CLI-first agents and direct-tool workflows are rising, so stable machine-readable output is becoming a developer-experience differentiator.

## Install and Run
No third-party dependencies are required. Use Python 3.10+.

```bash
python -m cli_output_json_schema_contract_miner samples/outputs.ndjson
python -m unittest discover -s tests
```

## Example

```bash
python -m cli_output_json_schema_contract_miner samples/outputs.ndjson
```

## Example Output
Run the command above to generate a Markdown or JSON report from the included sample.

## Roadmap
- Generate JSON Schema draft 2020-12
- Compare two sample sets for breaking changes
- Emit pytest fixtures

## License
MIT
