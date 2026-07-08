"""Plain-language explanations from technical stack outputs."""

import uuid
from typing import Any, Dict, Tuple

from models.responses import ContentArtifact, ContentSection, ReasoningHighlight


def generate_explanation(
    title: str,
    source_type: str,
    source_output: Dict[str, Any],
    audience: str = "general",
) -> Tuple[ContentArtifact, list]:
    intro = _intro_for_audience(title, source_type, audience)
    body = _explain_output(source_type, source_output)
    takeaway = _key_takeaway(source_type, source_output)

    sections = [
        ContentSection(section_id="intro", heading="What This Means", body=intro),
        ContentSection(section_id="detail", heading="In Detail", body=body),
        ContentSection(section_id="takeaway", heading="Key Takeaway", body=takeaway),
    ]

    full_content = "\n\n".join(f"## {s.heading}\n\n{s.body}" for s in sections)
    highlights = [
        ReasoningHighlight(
            principle="first_principles",
            summary="Explanation breaks complex agent outputs down to fundamental actionable insights.",
        )
    ]

    artifact = ContentArtifact(
        artifact_id=str(uuid.uuid4()),
        content_type="explanation",
        title=title,
        content=full_content,
        sections=sections,
        word_count=len(full_content.split()),
    )
    return artifact, highlights


def _intro_for_audience(title: str, source_type: str, audience: str) -> str:
    if audience == "technical":
        return f"Technical explanation of **{title}** derived from {source_type} outputs in the ForgeResonance stack."
    if audience == "executive":
        return (
            f"In brief: the agent stack has analyzed **{title}** and produced actionable findings. "
            f"This explanation summarizes what matters for decision-making."
        )
    return (
        f"The ForgeResonance agent swarm has processed **{title}**. "
        f"Here is a clear explanation of what was found and what it means for you."
    )


def _explain_output(source_type: str, output: Dict) -> str:
    if source_type == "simulation":
        prob = output.get("overall_success_probability", 0)
        return (
            f"We ran a simulation before committing to live execution. "
            f"The multi-agent funnel has a **{prob:.0%}** chance of succeeding end-to-end. "
            f"Each stage (research, analysis, build, archive) was evaluated independently. "
            f"{'Some bottlenecks were identified that should be addressed first.' if output.get('bottlenecks') else 'No critical bottlenecks were found.'}"
        )
    if source_type == "strategy":
        goal = output.get("root_goal", output.get("goal", "your goal"))
        n = len(output.get("sub_goals", []))
        return (
            f"Your goal — *{goal}* — was broken into **{n} sub-goals**, each assignable to a specialist agent. "
            f"The recommended approach uses the ForgeResonance funnel: Researcher gathers intelligence, "
            f"Economist validates viability, Builder creates artifacts, and Archivist stores everything for future use."
        )
    if source_type == "analysis":
        return (
            "The Economist applied a five-stage reasoning pipeline: First Principles, Stigmergic Autocatalysis, "
            "Data Grounding, Convergence Synthesis, and Delta Value Analysis. "
            "Each stage builds rigor and transparency into the strategic recommendation."
        )
    summary = output.get("summary", output.get("human_summary", ""))
    return summary or "The agent stack produced structured outputs ready for review and action."


def _key_takeaway(source_type: str, output: Dict) -> str:
    if source_type == "simulation":
        prob = output.get("overall_success_probability", 0)
        if prob >= 0.6:
            return "The simulation is favorable. Proceed with Orchestrator-led funnel execution."
        return "Address identified bottlenecks before proceeding to live execution."
    if source_type == "strategy":
        return "Send the recommended execution plan to the Orchestrator to begin multi-agent coordination."
    return "Review the full report and share with stakeholders. Archive key findings in ForgeArchivist."