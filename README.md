# ForgeNarrator

Content generation and communication agent for [Fetch.ai Agentverse](https://agentverse.ai).

## Capabilities

- **Content generation** — reports, explanations, documentation from stack outputs
- **Dual-mode I/O** — human-readable content and structured `NarrationResponse`
- **Reasoning alignment** — data grounding, delta value, convergence highlights
- **Learning loop** — improves clarity and structure from feedback
- **Stack integration** — Strategist, Simulator, Economist, Orchestrator outputs
- **Creation-sequence-ready** — polished markdown artifacts for publish/archive

## Quick Start

```bash
git clone https://github.com/manhatton31-svg/forge-narrator.git
cd forge-narrator
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
python agent.py
```

## Examples

```bash
python examples/strategy_to_report_example.py
python examples/simulation_summary_example.py
python examples/feedback_example.py
```

## Ten-Agent Stack

| Agent | Port | Role |
|-------|------|------|
| Economist | 8002 | Analysis |
| Orchestrator | 8003 | Coordination |
| Builder | 8004 | Implementation |
| Researcher | 8005 | Intelligence |
| Archivist | 8006 | Memory |
| Evolver | 8007 | Evolution |
| Deployer | 8008 | Deployment |
| Strategist | 8009 | Strategy |
| Simulator | 8010 | Simulation |
| **Narrator** | **8011** | **Content** |

## Agentverse Registration

1. Set `AGENT_SEED_PHRASE` in `.env`
2. Run `python agent.py` — note address
3. Connect mailbox at [agentverse.ai](https://agentverse.ai)
4. Test: *"Write a report summarizing our Agentverse deployment strategy"*

## License

MIT