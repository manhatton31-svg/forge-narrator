# Architecture

## Overview

ForgeNarrator transforms complex agent stack outputs into clear, human-readable content while preserving reasoning rigor.

## Components

```
agent.py                  → uAgent entry (chat + protocols)
generators/
  report_generator.py     → Full reports with reasoning + delta value
  explanation_generator.py→ Plain-language explanations by audience
  documentation_generator.py → Technical docs and integration references
utils/
  narration_engine.py     → Routes requests to generators
  learning.py             → Content style evolution from feedback
protocols/
  narration.py            → ForgeNarrationProtocol
  feedback.py             → ForgeNarratorFeedbackProtocol
```

## Content Types

| Type | Generator | Use Case |
|------|-----------|----------|
| report | report_generator | Strategies, simulations, analyses |
| explanation | explanation_generator | Stakeholder-friendly summaries |
| documentation | documentation_generator | Technical reference docs |
| summary | report_generator | Condensed report mode |