import json, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SmokeTest(unittest.TestCase):
    def test_cli_runs_on_sample(self):
        result = subprocess.run(['python', '-m', 'cli_output_json_schema_contract_miner', 'samples/outputs.ndjson'], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(result.stdout.strip())

if __name__ == '__main__':
    unittest.main()
