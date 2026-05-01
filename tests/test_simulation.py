import tempfile
import unittest
from pathlib import Path

from winwin_agents.config import load_config
from winwin_agents.simulation import run_simulation


class SimulationTests(unittest.TestCase):
    def test_sample_simulation_writes_outputs(self):
        stakeholders, issues = load_config(Path(__file__).parents[1] / "examples" / "sample_config.json")
        with tempfile.TemporaryDirectory() as tmp:
            state = run_simulation(stakeholders, issues, rounds=3, output_dir=tmp)
            self.assertIn(state.status, {"consensus", "best_effort"})
            self.assertTrue((Path(tmp) / "report.md").exists())
            self.assertTrue((Path(tmp) / "final_state.json").exists())
            self.assertTrue((Path(tmp) / "events.jsonl").exists())
            self.assertIsNotNone(state.final_proposal)


if __name__ == "__main__":
    unittest.main()
