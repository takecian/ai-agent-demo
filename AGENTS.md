# AGENTS.md

## Project Overview
This repository contains a demo project for an AI-powered customer support agent for a commerce web app.

The demo should showcase:
- A simple chat-based customer support experience
- An AI agent that can use tools
- Deterministic business logic where appropriate
- Reliability features such as fallback and escalation
- Clear architecture and evaluation thinking

This project is intended as an interview demo for an AI product engineering role.

## Product Goal
Build a demo where a user can ask support questions such as:
- "Where is my order?"
- "Can I get a refund?"
- "My package is delayed"
- "I want to talk to a human"

The system should:
1. Accept the user request from a simple web UI
2. Route the request to an AI agent backend
3. Let the AI agent choose tools when needed
4. Execute mock backend APIs
5. Return a user-friendly response
6. Escalate to a human when confidence is low or when requested

## Non-Goals
Do not build:
- A production-ready authentication system
- A real payment integration
- A real shipping provider integration
- A full design system
- Persistent multi-tenant architecture

Keep the project small, clear, and demoable.

## Preferred Tech Stack
- Frontend: React + TypeScript + Vite
- Backend: Python 3.11+
- API: FastAPI
- AI: OpenAI API with tool calling
- Storage: In-memory or simple JSON file storage for mock data

If implementation speed becomes an issue, prioritize:
1. backend agent loop
2. mock tools
3. simple frontend chat UI
4. evaluation harness
5. polish

## Core User Flows
### Flow 1: Order status
User asks where their order is.
Agent:
- identifies intent
- fetches order
- checks shipping status
- returns a clear answer

### Flow 2: Refund request
User asks for a refund.
Agent:
- checks order status and refund eligibility
- if eligible, submits a mock refund
- if not eligible, explains why

### Flow 3: Escalation
User asks for a human or the model is uncertain.
Agent:
- does not hallucinate
- returns an escalation response

## Required Capabilities
The implementation must include:
- A chat interface
- A backend agent loop
- At least 3 tools:
  - `get_order`
  - `check_shipping_status`
  - `submit_refund_request`
- Deterministic business rules for refund eligibility
- Human escalation path
- Basic logging
- Clear README

## Reliability Principles
When building this demo, optimize for trust rather than cleverness.
Use these principles:
- Prefer deterministic logic over LLM reasoning for business rules
- Use structured tool outputs
- Avoid making up order or refund details
- Escalate instead of guessing
- Show intermediate state in the UI when possible

## Coding Guidelines
- Keep functions small and explicit
- Use type hints where possible
- Prefer readability over abstraction
- Add comments only where they improve clarity
- Avoid premature generalization
- Keep the file structure simple

## Backend Guidelines
- Separate agent logic, tools, API routes, and domain models
- Put mock business data behind tool functions
- Keep business rules deterministic and testable
- Return structured responses from tools

## Frontend Guidelines
- Keep UI minimal and demo-friendly
- Show:
  - user messages
  - assistant messages
  - loading / progress states
  - escalation state
- Prioritize clarity over visual polish

## Suggested Repository Structure
.
├─ frontend/
│  ├─ src/
│  │  ├─ components/
│  │  ├─ hooks/
│  │  ├─ types/
│  │  ├─ api/
│  │  ├─ App.tsx
│  │  └─ main.tsx
│  ├─ package.json
│  └─ vite.config.ts
├─ backend/
│  ├─ app.py
│  ├─ agent.py
│  ├─ tools.py
│  ├─ models.py
│  ├─ policies.py
│  ├─ mock_data.py
│  └─ evals.py
├─ docs/
│  ├─ ARCHITECTURE.md
│  └─ DECISIONS.md
├─ README.md
├─ SPEC.md
├─ TASKS.md
├─ AGENTS.md
└─ .env.example

## Milestones
### Milestone 1
Basic FastAPI app with mock order tools

### Milestone 2
Agent loop with tool calling

### Milestone 3
Simple React chat client

### Milestone 4
Refund policy and escalation flow

### Milestone 5
README, architecture doc, and demo polish

## Definition of Done
This demo is done when:
- The user can ask about an order
- The agent can call tools and answer correctly
- Refund requests follow deterministic rules
- Escalation works
- The app is demoable in under 5 minutes
- The code and docs are easy to understand in an interview

## How an AI Coding Agent Should Work
When making progress:
1. Read `SPEC.md`
2. Read `TASKS.md`
3. Implement the highest-priority unfinished task
4. Keep changes small and coherent
5. Update `TASKS.md` as tasks are completed
6. Do not introduce unnecessary frameworks
7. Prefer working software over broad scaffolding

## If Tradeoffs Are Needed
Choose:
- simpler architecture
- clearer demo story
- stronger reliability
over:
- fancy abstractions
- over-engineering
- broad feature scope