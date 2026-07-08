"""Request models for ForgeNarrator."""

from enum import Enum
from typing import Any, Dict, List, Optional

from uagents import Model


class OperationMode(str, Enum):
    HUMAN = "human"
    AGENTIC = "agentic"


class ContentType(str, Enum):
    REPORT = "report"
    EXPLANATION = "explanation"
    DOCUMENTATION = "documentation"
    SUMMARY = "summary"


class SourceType(str, Enum):
    STRATEGY = "strategy"
    SIMULATION = "simulation"
    ANALYSIS = "analysis"
    EXECUTION_PLAN = "execution_plan"
    RESEARCH = "research"
    BUILD = "build"
    GENERIC = "generic"


class NarrationRequest(Model):
    """Generate human-facing content from stack outputs."""

    title: str
    source_type: str = SourceType.GENERIC.value
    content_type: str = ContentType.REPORT.value
    mode: str = OperationMode.AGENTIC.value
    source_output: Dict[str, Any] = {}
    source_agent: Optional[str] = None
    audience: str = "general"
    include_reasoning: bool = True
    include_delta_value: bool = True
    constraints: List[str] = []
    request_id: Optional[str] = None
    correlation_id: Optional[str] = None


class FeedbackRequest(Model):
    """Learning loop input for content quality."""

    target_request_id: str
    rating: int
    feedback_type: str = "general"
    comments: str = ""
    suggested_improvements: List[str] = []
    source: str = "agent"
    correlation_id: Optional[str] = None