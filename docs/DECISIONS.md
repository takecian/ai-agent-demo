# DECISIONS.md

## Decision 1
Use FastAPI for the backend because it is fast to prototype and easy to read in an interview.

## Decision 2
Use React + TypeScript for the frontend because it is fast to build, easy to demo, and sufficient for showing AI product UX.

## Decision 3
Use tool calling for factual retrieval and deterministic code for business rules.

## Decision 4
Do not build a generic multi-agent framework. Build only what is necessary for the support demo.

## Decision 5
Prioritize trust and clarity over feature breadth.

## Decision 6
Support local execution via Ollama (`qwen3` or similar local models) to ensure the demo is completely self-contained, avoiding dependencies on network conditions or arbitrary cloud API key limitations during an interview scenario.