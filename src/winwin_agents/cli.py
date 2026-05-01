from __future__ import annotations

import argparse
from pathlib import Path

from .config import load_config
from .simulation import run_simulation


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a multi-agent win-win optimization simulation.")
    parser.add_argument("--config", required=True, help="Path to a JSON config file.")
    parser.add_argument("--rounds", type=int, default=5, help="Maximum negotiation rounds.")
    parser.add_argument("--output", default="outputs", help="Output directory for events, state, and report.")
    parser.add_argument("--show-report", action="store_true", help="Print the final report to stdout.")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    stakeholders, issues = load_config(args.config)
    state = run_simulation(stakeholders, issues, rounds=args.rounds, output_dir=args.output)
    report_path = Path(args.output) / "report.md"
    print(f"status={state.status}")
    print(f"report={report_path}")
    if args.show_report:
        print(report_path.read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
