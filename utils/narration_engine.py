"""Core narration engine — routes to content generators."""

import uuid
from typing import Any, Optional

from generators import generate_documentation, generate_explanation, generate_report
from models.requests import ContentType, NarrationRequest, OperationMode, SourceType
from models.responses import NarrationResponse

AGENT_VERSION = "1.0.0"


class NarrationEngine:
    def __init__(self, storage: Optional[Any] = None):
        self.storage = storage

    def narrate(self, request: NarrationRequest) -> NarrationResponse:
        request_id = request.request_id or str(uuid.uuid4())
        narration_id = str(uuid.uuid4())
        output = request.source_output or {}

        if request.content_type == ContentType.EXPLANATION.value:
            artifact, highlights = generate_explanation(
                request.title, request.source_type, output, request.audience
            )
        elif request.content_type == ContentType.DOCUMENTATION.value:
            artifact, highlights = generate_documentation(
                request.title, request.source_type, output
            )
        else:
            artifact, highlights = generate_report(
                request.title,
                request.source_type,
                output,
                include_reasoning=request.include_reasoning,
                include_delta_value=request.include_delta_value,
            )

        human_content = artifact.content if request.mode == OperationMode.HUMAN.value else None
        human_summary = None
        if request.mode == OperationMode.HUMAN.value:
            human_summary = f"# {artifact.title}\n\n{artifact.content[:1500]}"
            if len(artifact.content) > 1500:
                human_summary += "\n\n..."

        archivist_actions = [
            {
                "action": "store_content",
                "narration_id": narration_id,
                "title": request.title,
                "content_type": request.content_type,
                "artifact_id": artifact.artifact_id,
            }
        ]

        if self.storage:
            self.storage.set(f"narration_{narration_id}", request.title)

        return NarrationResponse(
            request_id=request_id,
            narration_id=narration_id,
            correlation_id=request.correlation_id,
            mode=request.mode,
            content_type=request.content_type,
            source_type=request.source_type,
            artifact=artifact,
            human_content=human_content,
            reasoning_highlights=highlights,
            archivist_actions=archivist_actions,
            human_summary=human_summary,
            confidence=0.88,
            version=AGENT_VERSION,
        )

    def infer_source_type(self, text: str) -> str:
        lower = text.lower()
        if "simulat" in lower:
            return SourceType.SIMULATION.value
        if "strateg" in lower or "plan" in lower:
            return SourceType.STRATEGY.value
        if "analys" in lower or "economist" in lower:
            return SourceType.ANALYSIS.value
        if "build" in lower or "artifact" in lower:
            return SourceType.BUILD.value
        if "research" in lower:
            return SourceType.RESEARCH.value
        if "execut" in lower or "funnel" in lower:
            return SourceType.EXECUTION_PLAN.value
        return SourceType.GENERIC.value