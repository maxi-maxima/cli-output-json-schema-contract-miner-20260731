import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SmokeTest(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            ["python", "-m", "cli_output_json_schema_contract_miner", *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )

    def test_cli_runs_on_sample(self):
        result = self.run_cli("samples/outputs.ndjson")
        self.assertEqual(result.returncode, 0, result.stderr)
        schema = json.loads(result.stdout)
        self.assertIn("properties", schema)
        self.assertEqual(schema["properties"]["items"]["type"], "array")

    def test_markdown_contract_lists_required_and_optional_fields(self):
        result = self.run_cli("samples/outputs.ndjson", "--format", "markdown")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("| `$.id` | `string` | yes |", result.stdout)
        self.assertIn("| `$.error` | `string` | no |", result.stdout)
        self.assertIn("| `$.items[].path` | `string` | yes |", result.stdout)


if __name__ == "__main__":
    unittest.main()
