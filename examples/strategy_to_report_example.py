import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import NarrationRequest, OperationMode, SourceType
from utils.narration_engine import NarrationEngine

STRATEGY_OUTPUT = {
    "root_goal": "Launch multi-agent research pipeline on Agentverse",
    "sub_goals": [
        "Research market and technical landscape",
        "Analyze economic viability",
        "Build and deploy agent funnel",
        "Archive outcomes for continuous improvement",
    ],
    "strategic_options": [
        {
            "title": "ForgeResonance Funnel",
            "description": "Researcher → Economist → Builder pipeline",
            "recommended": True,
        },
        {
            "title": "Legacy Baseline",
            "description": "Manual human coordination",
            "recommended": False,
        },
    ],
    "delta_value": {
        "baseline_approach": "Manual planning and handoffs",
        "recommended_approach": "Multi-agent funnel execution",
        "delta_summary": "10-100x coordination efficiency",
        "exceeds_cost": True,
    },
}


def main():
    print("=" * 60, "\nSTRATEGY TO REPORT EXAMPLE\n", "=" * 60)
    engine = NarrationEngine()
    resp = engine.narrate(
        NarrationRequest(
            title="Agentverse Research Pipeline Strategy",
            source_type=SourceType.STRATEGY.value,
            mode=OperationMode.HUMAN.value,
            source_output=STRATEGY_OUTPUT,
            include_reasoning=True,
            include_delta_value=True,
        )
    )
    print(resp.human_summary or resp.artifact.content)
    print(f"\nNarration ID: {resp.narration_id}")
    print(f"Sections: {len(resp.artifact.sections)} | Words: {resp.artifact.word_count}")
    print(f"Reasoning highlights: {len(resp.reasoning_highlights)}")


if __name__ == "__main__":
    main()