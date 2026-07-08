# Learning Loop

## Storage Keys

| Key | Purpose |
|-----|---------|
| `fn_feedback_log` | Rolling feedback log (last 500) |
| `fn_content_stats` | Aggregate ratings by type |
| `fn_content_style` | Proposed style improvements |

## Feedback Flow

1. Send `FeedbackRequest` with rating (1–5)
2. Entry logged; stats updated
3. Rating ≤ 2 triggers content style proposal

## Style Evolution (Phase 3)

Low-rated feedback proposes:
- Clearer executive summaries
- Audience-appropriate language
- Better delta value exposition
- Separate technical appendices

Stored with `pending_review` for human oversight.