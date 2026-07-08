import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import ContentType, NarrationRequest, OperationMode, SourceType
from utils.narration_engine import NarrationEngine

SIMULATION_OUTPUT = {
    "overall_success_probability": 0.58,
    "predicted_total_latency_seconds": 230,
    "predicted_quality_score": 0.82,
    "stage_outcomes": [
        {"stage_name": "research", "agent_id": "forge-researcher", "predicted_success_rate": 0.88},
        {"stage_name": "analysis", "agent_id": "stigmergic-economist", "predicted_success_rate": 0.85},
        {"stage_name": "build", "agent_id": "forge-builder", "predicted_success_rate": 0.82},
    ],
    "bottlenecks": ["forge-archivist underperforming on knowledge_retention"],
    "recommendations": [
        "Address Archivist bottlenecks before live execution",
        "Store all stage outputs to improve future simulations",
    ],
}


def main():
    print("=" * 60, "\nSIMULATION SUMMARY EXAMPLE\n", "=" * 60)
    engine = NarrationEngine()
    resp = engine.narrate(
        NarrationRequest(
            title="Pre-Flight Simulation: Customer Support Swarm",
            source_type=SourceType.SIMULATION.value,
            content_type=ContentType.EXPLANATION.value,
            mode=OperationMode.HUMAN.value,
            source_output=SIMULATION_OUTPUT,
            audience="executive",
        )
    )
    print(resp.artifact.content)
    print(f"\n--- Archivist Actions ---")
    for action in resp.archivist_actions:
        print(action)


if __name__ == "__main__":
    main()