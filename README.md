# Multi-Agent Win-Win Optimization System

A runnable Python reference implementation for a multi-agent collaboration system that turns stakeholder goals into Pareto-aware, win-win proposals.

It is designed as a compact engineering demo for scenarios such as:

- product roadmap trade-off negotiation
- token/cost/quality planning
- team resource allocation
- partner incentive balancing
- internal project prioritization

The system does **not** require any paid API by default. It uses deterministic local agents, and includes an optional OpenAI-compatible adapter interface you can extend.

## What it demonstrates

1. **Multi-agent collaboration**
   - Stakeholder agents independently propose preferred options.
   - A coordinator agent gathers messages and controls negotiation rounds.
   - An optimizer agent searches the option space for balanced proposals.
   - A critic agent checks fairness thresholds and detects blockers.
   - A reporter agent generates a decision memo.

2. **Win-win scoring**
   - Average utility rewards global value.
   - Minimum utility rewards fairness.
   - Nash social welfare rewards balanced gains.
   - Conflict penalty discourages extreme outcomes.

3. **Traceable decision flow**
   - Every round is recorded in `outputs/events.jsonl`.
   - Final state is saved in `outputs/final_state.json`.
   - A readable markdown report is written to `outputs/report.md`.

## Quick start

```bash
cd multi_agent_winwin_system
export PYTHONPATH=src
python -m winwin_agents.cli --config examples/sample_config.json --rounds 5 --output outputs --show-report
```

Run tests:

```bash
export PYTHONPATH=src
python -m unittest discover -s tests
```

## Project structure

```text
multi_agent_winwin_system/
├── examples/
│   ├── sample_config.json
│   └── q4_answer_template.md
├── scripts/
│   └── run_demo.sh
├── src/winwin_agents/
│   ├── agents/
│   │   ├── base.py
│   │   ├── coordinator.py
│   │   ├── critic.py
│   │   ├── optimizer.py
│   │   ├── reporter.py
│   │   └── stakeholder.py
│   ├── cli.py
│   ├── config.py
│   ├── memory.py
│   ├── models.py
│   ├── scoring.py
│   └── simulation.py
└── tests/
    ├── test_scoring.py
    └── test_simulation.py
```

## Input config format

A config file defines stakeholders, weighted criteria, issues, and discrete options.
Each issue option has criterion effects in the range `[-1, 1]`.

Positive weights mean the stakeholder prefers more of a criterion. Negative weights mean the stakeholder prefers less of that criterion.

## CLI options

```bash
python -m winwin_agents.cli \
  --config examples/sample_config.json \
  --rounds 5 \
  --output outputs \
  --show-report
```

Arguments:

- `--config`: path to JSON config
- `--rounds`: max negotiation rounds
- `--output`: output directory
- `--show-report`: print final markdown report to stdout

## Extending the system

Useful extension points:

- Add custom agent behavior in `src/winwin_agents/agents/`.
- Add new scoring functions in `src/winwin_agents/scoring.py`.
- Replace deterministic text generation with an LLM adapter in your own agent subclass.
- Add persistence by swapping `JsonlMemory` with a database-backed memory class.

## Example outcome

The bundled sample simulates a token-plan and reward-budget negotiation among growth, infra, user, and finance agents. The final output selects the combination with the best fairness-adjusted Nash score and provides blockers, accepted consensus, and a decision memo.
