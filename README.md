# Mobile AI Support Agent Demo

A demo of a web-based AI customer support agent for a commerce app.

This project is designed to demonstrate:
- AI agent tool use
- product-oriented AI UX
- deterministic business logic
- fallback and escalation behavior
- clear system design for an interview setting

## Demo Scenario
A user interacts with support in a web chat UI and asks questions like:

- "Where is my order?"
- "My package is delayed"
- "Can I get a refund?"
- "Connect me to a human"

The AI agent can:
- look up order information
- check shipping status
- evaluate refund eligibility
- submit a mock refund request
- escalate to a human when needed

## Why This Demo
This project is intentionally focused on trust and product quality rather than raw model cleverness.

Key ideas:

- use LLMs for fuzzy language understanding
- use deterministic logic for business rules
- use tools for factual retrieval
- escalate instead of hallucinating

## Architecture

High-level flow:

User → React App → FastAPI Backend → AI Agent → Tools / Policies → Response

Main backend components:

- `agent.py` — agent loop and tool orchestration  
- `tools.py` — tool interfaces for mock commerce operations  
- `policies.py` — deterministic refund rules  
- `models.py` — request / response schemas  
- `mock_data.py` — fake orders and shipping data  
- `evals.py` — basic evaluation cases  

Main frontend components:

- chat UI
- message list
- composer
- loading state
- escalation state

## Core Features

- chat UI
- AI agent with tool calling
- order lookup
- shipping status lookup
- refund request flow
- escalation to human support
- basic logging and eval coverage

## Example Conversations

### Order status

User:
> Where is my order?

Agent:
> I checked your order #12345. It is currently in transit and is expected to arrive tomorrow.

### Refund request

User:
> My package is late. Can I get a refund?

Agent:
> I checked your order status and refund policy. Your order is not yet eligible for a refund, but I can escalate this to a human support agent if you'd like.

### Escalation

User:
> I want to talk to a human.

Agent:
> Understood. I’ll escalate this conversation to a human support agent.

## Reliability Approach

This demo is designed around these principles:

- retrieve facts using tools
- apply business rules deterministically
- never fabricate order data
- escalate on uncertainty
- keep responses user-friendly and transparent

## Local Development

### Backend

Run the backend server:

    cd backend
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn app:app --reload

The API will run at:

    http://localhost:8000

### Frontend

Run the React frontend:

    cd frontend
    npm install
    npm run dev

The frontend will run at:

    http://localhost:5173

## Environment Variables

Copy `.env.example` to `.env` and set:

- `OPENAI_API_KEY`
- `OPENAI_MODEL`
- `VITE_API_BASE_URL`

Example:

    OPENAI_API_KEY=your_api_key_here
    OPENAI_MODEL=gpt-4.1
    VITE_API_BASE_URL=http://localhost:8000

## Evaluation

The repository includes a lightweight evaluation harness for checking expected behavior on common support scenarios.

Target evaluation dimensions:

- correct tool selection
- factual accuracy
- policy correctness
- escalation correctness

## Interview Framing

In an interview, this demo can be presented in three parts:

1. User flow demo
2. Architecture walkthrough
3. Tradeoffs and reliability strategy

## Suggested Demo Script

A short interview demo could follow this flow:

1. Ask: "Where is my order?"
2. Show that the backend uses tools to retrieve order and shipping information
3. Ask: "Can I get a refund?"
4. Show that refund eligibility is determined by policy logic, not just the LLM
5. Ask: "Connect me to a human"
6. Show the escalation path
7. Explain why this architecture improves trust and reliability

## Repository Structure

    mobile-ai-support-agent/
    ├─ frontend/
    │  ├─ src/
    │  │  ├─ api/
    │  │  ├─ components/
    │  │  ├─ hooks/
    │  │  ├─ types/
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

## Future Improvements

- conversation memory
- better confidence scoring
- richer escalation workflow
- analytics dashboard
- support event timeline UI
- unit and integration tests