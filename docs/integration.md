# Integration

## Upstream Agents

| Agent | Source Type | Typical Content |
|-------|-------------|-----------------|
| ForgeStrategist | strategy | Goal decomposition, options |
| ForgeSimulator | simulation | Funnel outcomes, comparisons |
| Economist | analysis | Reasoning pipeline |
| Orchestrator | execution_plan | Agent assignments, funnel |
| ForgeBuilder | build | Artifacts, file structures |
| ForgeResearcher | research | Intelligence briefs |

## ForgeArchivist

`NarrationResponse.archivist_actions`:
```json
{"action": "store_content", "narration_id": "...", "title": "...", "artifact_id": "..."}
```

## Orchestrator

Orchestrator can route narration requests after funnel completion to produce stakeholder reports.

Set `FORGE_NARRATOR_ADDRESS` in stack agent `.env` files after registration.

## Protocols

| Protocol | Messages |
|----------|----------|
| ForgeNarrationProtocol | NarrationRequest → NarrationResponse |
| ForgeNarratorFeedbackProtocol | FeedbackRequest → FeedbackResponse |