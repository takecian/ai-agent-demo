# ARCHITECTURE.md

## Overview
This project demonstrates a web-based AI support agent for commerce use cases.

The architecture is intentionally simple:

React Client → FastAPI Backend → Agent Loop → Tools / Policies → Response

## Components

### React Client
Responsibilities:
- send user messages
- display assistant responses
- show loading / progress state
- show escalation state

### Backend API
Responsibilities:
- receive chat requests
- call the agent
- return structured responses

### Agent Loop
Responsibilities:
- interpret user intent
- decide whether tools are needed
- invoke tools
- synthesize a final response
- escalate when needed

### Tools
Responsibilities:
- fetch mock order data
- fetch shipping status
- request refund actions

### Policies
Responsibilities:
- enforce deterministic refund eligibility
- avoid relying on LLM reasoning for business rules

## Design Decisions

### Why tool-based?
Support experiences require factual accuracy. The agent should retrieve facts from tools instead of inventing them.

### Why deterministic refund logic?
Refund eligibility is a business policy, not a language task. This logic must be testable and reliable.

### Why escalation?
The system should preserve trust. If confidence is low or the user explicitly asks, escalate instead of guessing.

### Why React frontend?
This demo prioritizes speed of iteration and easy demoability while still highlighting product and UX thinking.

## Reliability Strategy
- tool-based factual retrieval
- deterministic business rules
- escalation on uncertainty
- concise and transparent responses

## Limitations
- mock backend only
- limited memory
- no real authentication
- no real support ticketing integration

## Future Extensions
- richer memory model
- confidence scoring
- real support ticket integration
- analytics and eval dashboards