# cli-output-json-schema-contract-miner-20260731

Mine example JSON CLI outputs into a lightweight schema and contract checklist.

## 解决的痛点
Agent-driven automation breaks when CLI JSON output changes, yet many small tools have examples but no explicit output contract.

## 为什么现在值得做
CLI-first agents and direct-tool workflows are rising, so stable machine-readable output is becoming a developer-experience differentiator.

## 安装与运行
无需第三方依赖，Python 3.10+ 即可。

```bash
python -m cli_output_json_schema_contract_miner samples/outputs.ndjson
python -m unittest discover -s tests
```

## 示例

```bash
python -m cli_output_json_schema_contract_miner samples/outputs.ndjson
```

## 路线图
- Generate JSON Schema draft 2020-12
- Compare two sample sets for breaking changes
- Emit pytest fixtures

## License
MIT
