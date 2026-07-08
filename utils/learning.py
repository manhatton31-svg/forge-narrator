"""Learning loop for ForgeNarrator."""

import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict

from models.requests import FeedbackRequest
from models.responses import FeedbackResponse

LOG_KEY = "fn_feedback_log"
STATS_KEY = "fn_content_stats"
STYLE_KEY = "fn_content_style"


class LearningLoop:
    def __init__(self, storage: Any):
        self.storage = storage

    def record_feedback(self, feedback: FeedbackRequest) -> FeedbackResponse:
        fid = str(uuid.uuid4())
        entry = {
            "id": fid,
            "target_request_id": feedback.target_request_id,
            "rating": feedback.rating,
            "feedback_type": feedback.feedback_type,
            "comments": feedback.comments,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        log = json.loads(self.storage.get(LOG_KEY)) if self.storage.has(LOG_KEY) else []
        log.append(entry)
        self.storage.set(LOG_KEY, json.dumps(log[-500:]))

        self._update_stats(feedback.rating, feedback.feedback_type)

        style_update = None
        if feedback.rating <= 2:
            style_update = (
                "Content quality below threshold; improve section structure, "
                "executive summary clarity, and delta value exposition"
            )
            proposals = (
                json.loads(self.storage.get(STYLE_KEY)) if self.storage.has(STYLE_KEY) else []
            )
            proposals.append(
                {
                    "proposed_at": entry["timestamp"],
                    "trigger": feedback.comments,
                    "status": "pending_review",
                }
            )
            self.storage.set(STYLE_KEY, json.dumps(proposals[-20:]))

        return FeedbackResponse(
            feedback_id=fid,
            accepted=True,
            message="Content feedback recorded.",
            improvement_opportunities=feedback.suggested_improvements,
            content_style_proposed=style_update is not None,
            content_style_summary=style_update,
        )

    def _update_stats(self, rating: int, feedback_type: str) -> None:
        stats: Dict = (
            json.loads(self.storage.get(STATS_KEY)) if self.storage.has(STATS_KEY) else {}
        )
        stats["total_feedback"] = stats.get("total_feedback", 0) + 1
        stats["avg_rating"] = round(
            (stats.get("avg_rating", 0) * (stats["total_feedback"] - 1) + rating)
            / stats["total_feedback"],
            2,
        )
        by_type = stats.get("by_type", {})
        by_type[feedback_type] = by_type.get(feedback_type, 0) + 1
        stats["by_type"] = by_type
        self.storage.set(STATS_KEY, json.dumps(stats))