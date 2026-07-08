"""Response models for ForgeNarrator."""

from typing import Any, Dict, List, Optional

from uagents import Model


class ContentSection(Model):
    section_id: str
    heading: str
    body: str
    section_type: str = "text"


class ContentArtifact(Model):
    artifact_id: str
    content_type: str
    title: str
    format: str = "markdown"
    content: str
    sections: List[ContentSection] = []
    word_count: int = 0


class ReasoningHighlight(Model):
    principle: str
    summary: str


class NarrationResponse(Model):
    request_id: Optional[str] = None
    narration_id: str
    correlation_id: Optional[str] = None
    mode: str = "agentic"
    content_type: str
    source_type: str
    artifact: ContentArtifact
    human_content: Optional[str] = None
    reasoning_highlights: List[ReasoningHighlight] = []
    archivist_actions: List[Dict[str, Any]] = []
    human_summary: Optional[str] = None
    confidence: float = 0.0
    version: str = "1.0.0"


class FeedbackResponse(Model):
    feedback_id: str
    accepted: bool
    message: str
    improvement_opportunities: List[str] = []
    content_style_proposed: bool = False
    content_style_summary: Optional[str] = None