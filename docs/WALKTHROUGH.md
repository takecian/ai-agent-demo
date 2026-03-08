# Demo Walkthrough

## Setup & Execution
This system relies entirely on local tools, emphasizing privacy and zero-cost local execution during the demo.

1. Ensure [Ollama](https://ollama.com/) is installed and running with the `qwen3:latest` model pulled (`ollama run qwen3`).
2. Start the Backend API:
   ```bash
   cd backend
   source .venv/bin/activate
   uvicorn app:app --reload
   ```
3. Start the Frontend UI:
   ```bash
   cd frontend
   npm run dev
   ```
4. Open your browser to `http://localhost:5173`.

## Demo Script

The purpose of this walkthrough is to demonstrate the agent's ability to trigger deterministic tools and fall back gracefully, rather than relying on pure LLM knowledge.

### Scenario 1: Order Status Check
**Goal**: Show factual data retrieval.
- **User**: "Where is my order 12345?"
- **Expected System Action**: The agent parses the ID `12345`, calls the `get_order` tool, then the `check_shipping_status` tool. 
- **Expected Response**: The agent responds that the order is "In transit, expected tomorrow".

### Scenario 2: Refund Request Denied
**Goal**: Show deterministic policy enforcement over agent reasoning.
- **User**: "My package is late. Can I get a refund for order 11111?"
- **Expected System Action**: The agent calls `get_refund_eligibility`. 
- **Expected Response**: The agent responds that the refund is not permitted because the order has not been delivered yet.

### Scenario 3: Explicit Human Escalation
**Goal**: Show hard-coded safety guardrails.
- **User**: "I am frustrated. Connect me to a human."
- **Expected System Action**: The system detects the escalation intent via code heuristics before or during the agent loop.
- **Expected Response**: The chat displays a yellow "Human Support" banner and informs the user they are being transferred.

### Note to Presenter
- Make sure to emphasize that business policies (like refunds) are handled in `backend/policies.py` using plain Python constraints, not prompted into the LLM. 
- Stress the importance of testability in AI-enhanced products.
