"""Report generation from strategy, simulation, and analysis outputs."""

import uuid
from typing import Any, Dict, List, Tuple

from models.responses import ContentArtifact, ContentSection, ReasoningHighlight


def _section(sid: str, heading: str, body: str, stype: str = "text") -> ContentSection:
    return ContentSection(section_id=sid, heading=heading, body=body, section_type=stype)


def generate_report(
    title: str,
    source_type: str,
    source_output: Dict[str, Any],
    include_reasoning: bool = True,
    include_delta_value: bool = True,
) -> Tuple[ContentArtifact, List[ReasoningHighlight]]:
    sections: List[ContentSection] = []
    highlights: List[ReasoningHighlight] = []

    sections.append(
        _section("exec", "Executive Summary", _executive_summary(title, source_type, source_output))
    )

    if source_type == "strategy":
        sections.extend(_strategy_sections(source_output))
    elif source_type == "simulation":
        sections.extend(_simulation_sections(source_output))
    elif source_type == "analysis":
        sections.extend(_analysis_sections(source_output))
    elif source_type == "execution_plan":
        sections.extend(_plan_sections(source_output))
    else:
        sections.append(
            _section("body", "Content", source_output.get("summary", source_output.get("text", str(source_output))))
        )

    if include_reasoning:
        highlights = _reasoning_highlights(source_output, source_type)
        if highlights:
            reasoning_body = "\n".join(f"**{h.principle}**: {h.summary}" for h in highlights)
            sections.append(_section("reasoning", "Reasoning Foundation", reasoning_body))

    if include_delta_value:
        delta = _delta_section(source_output, source_type)
        if delta:
            sections.append(_section("delta", "Delta Value Assessment", delta))
            highlights.append(
                ReasoningHighlight(
                    principle="delta_value",
                    summary=delta[:200],
                )
            )

    sections.append(_section("next", "Recommended Next Steps", _next_steps(source_type, source_output)))

    full_content = "\n\n".join(f"## {s.heading}\n\n{s.body}" for s in sections)
    artifact = ContentArtifact(
        artifact_id=str(uuid.uuid4()),
        content_type="report",
        title=title,
        content=full_content,
        sections=sections,
        word_count=len(full_content.split()),
    )
    return artifact, highlights


def _executive_summary(title: str, source_type: str, output: Dict) -> str:
    if source_type == "simulation":
        prob = output.get("overall_success_probability", output.get("success_probability", "N/A"))
        return (
            f"This report summarizes simulation results for **{title}**. "
            f"Predicted success probability: **{prob}**. "
            f"The simulation evaluated multi-agent funnel performance before live execution."
        )
    if source_type == "strategy":
        goal = output.get("root_goal", output.get("goal", title))
        return (
            f"Strategic analysis for **{goal}**. "
            f"This report decomposes the goal into actionable sub-goals and recommends "
            f"a multi-agent execution approach aligned with ForgeResonance principles."
        )
    return f"Comprehensive report on **{title}**, generated from {source_type} outputs of the ForgeResonance agent stack."


def _strategy_sections(output: Dict) -> List[ContentSection]:
    sections = []
    sub_goals = output.get("sub_goals", [])
    if sub_goals:
        body = "\n".join(f"- {g}" for g in sub_goals)
        sections.append(_section("decomp", "Goal Decomposition", body))
    options = output.get("strategic_options", output.get("options", []))
    if options:
        lines = []
        for o in options:
            name = o.get("title", o.get("option_name", "Option"))
            rec = " *(Recommended)*" if o.get("recommended") else ""
            lines.append(f"- **{name}**{rec}: {o.get('description', '')}")
        sections.append(_section("options", "Strategic Options", "\n".join(lines)))
    return sections


def _simulation_sections(output: Dict) -> List[ContentSection]:
    sections = []
    prob = output.get("overall_success_probability")
    latency = output.get("predicted_total_latency_seconds")
    if prob is not None:
        sections.append(
            _section(
                "outcomes",
                "Predicted Outcomes",
                f"- Success probability: **{prob:.0%}**\n"
                f"- Total latency: **{latency:.0f}s**\n"
                f"- Quality score: **{output.get('predicted_quality_score', 'N/A')}**",
            )
        )
    stages = output.get("stage_outcomes", [])
    if stages:
        lines = []
        for s in stages:
            name = s.get("stage_name", "stage")
            agent = s.get("agent_id", "")
            rate = s.get("predicted_success_rate", 0)
            lines.append(f"- **{name}** ({agent}): {rate:.0%} success")
        sections.append(_section("stages", "Stage-by-Stage Results", "\n".join(lines)))
    bottlenecks = output.get("bottlenecks", [])
    if bottlenecks:
        sections.append(_section("risks", "Identified Bottlenecks", "\n".join(f"- {b}" for b in bottlenecks)))
    return sections


def _analysis_sections(output: Dict) -> List[ContentSection]:
    pipeline = output.get("pipeline", output.get("reasoning_stages", {}))
    sections = []
    if isinstance(pipeline, dict):
        for key, val in pipeline.items():
            if isinstance(val, dict):
                sections.append(
                    _section(key, key.replace("_", " ").title(), val.get("analysis", str(val)))
                )
    elif isinstance(pipeline, list):
        for stage in pipeline:
            name = stage.get("stage_name", "stage") if isinstance(stage, dict) else str(stage)
            analysis = stage.get("analysis", "") if isinstance(stage, dict) else ""
            sections.append(_section(name, name.replace("_", " ").title(), analysis))
    return sections


def _plan_sections(output: Dict) -> List[ContentSection]:
    sections = []
    assignments = output.get("agent_assignments", [])
    if assignments:
        lines = [f"- **{a.get('agent_name', a.get('agent_id'))}**: {a.get('tasks', ['TBD'])[0]}" for a in assignments]
        sections.append(_section("team", "Agent Assignments", "\n".join(lines)))
    stages = output.get("funnel_stages", [])
    if stages:
        lines = [f"{s.get('stage_index', 0) + 1}. {s.get('stage_name')} → {s.get('agent_id')}" for s in stages]
        sections.append(_section("funnel", "Funnel Pipeline", "\n".join(lines)))
    return sections


def _reasoning_highlights(output: Dict, source_type: str) -> List[ReasoningHighlight]:
    highlights = [
        ReasoningHighlight(
            principle="data_grounding",
            summary="Recommendations supported by agentic economy metrics and stack performance data.",
        ),
        ReasoningHighlight(
            principle="convergence",
            summary="Content synthesizes outputs from multiple specialist agents into a unified narrative.",
        ),
    ]
    if source_type in ("strategy", "simulation", "analysis"):
        highlights.append(
            ReasoningHighlight(
                principle="stigmergic_autocatalysis",
                summary="Each agent output becomes a signal that reduces coordination cost for downstream work.",
            )
        )
    return highlights


def _delta_section(output: Dict, source_type: str) -> str:
    delta = output.get("delta_value", output.get("delta_insight", {}))
    if isinstance(delta, dict):
        baseline = delta.get("baseline_approach", delta.get("baseline_description", ""))
        recommended = delta.get("recommended_approach", delta.get("best_option_name", ""))
        summary = delta.get("delta_summary", delta.get("delta_value", ""))
        exceeds = delta.get("exceeds_cost", True)
        return (
            f"**Baseline:** {baseline}\n\n"
            f"**Recommended:** {recommended}\n\n"
            f"**Assessment:** {summary}\n\n"
            f"Delta exceeds cost: **{exceeds}**"
        )
    if source_type == "simulation":
        prob = output.get("overall_success_probability", 0)
        return f"Simulated agent-native approach shows **{prob:.0%}** success vs legacy manual coordination baseline."
    return ""


def _next_steps(source_type: str, output: Dict) -> str:
    recs = output.get("recommendations", [])
    if recs:
        return "\n".join(f"- {r}" for r in recs)
    defaults = {
        "strategy": "- Review strategic options with stakeholders\n- Send execution plan to Orchestrator",
        "simulation": "- Address bottlenecks before live execution\n- Proceed if success probability exceeds 60%",
        "analysis": "- Share findings with Strategist for plan refinement\n- Archive in ForgeArchivist",
        "execution_plan": "- Orchestrator initiates funnel execution\n- Monitor stage outcomes",
    }
    return defaults.get(source_type, "- Review content with stakeholders\n- Archive key artifacts in ForgeArchivist")