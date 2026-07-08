import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.requests import FeedbackRequest


class MockStorage:
    def __init__(self):
        self._data = {}

    def set(self, key, value):
        self._data[key] = value

    def get(self, key):
        return self._data[key]

    def has(self, key):
        return key in self._data


def main():
    print("=" * 60, "\nNARRATOR LEARNING LOOP\n", "=" * 60)
    from utils.learning import LearningLoop

    loop = LearningLoop(storage=MockStorage())
    resp = loop.record_feedback(
        FeedbackRequest(
            target_request_id="narration-abc123",
            rating=2,
            feedback_type="clarity",
            comments="Executive summary too technical for stakeholder audience",
            suggested_improvements=["Add plain-language intro", "Separate technical appendix"],
        )
    )
    print(f"Feedback accepted: {resp.accepted}")
    print(f"Style update proposed: {resp.content_style_proposed}")
    print(resp.content_style_summary or resp.message)


if __name__ == "__main__":
    main()