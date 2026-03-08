# TASKS.md

## Priority Legend
- P0: must have
- P1: should have
- P2: nice to have

## P0 Tasks

### Project setup
- [x] Create repository structure
- [x] Add backend FastAPI app skeleton
- [x] Add frontend React + TypeScript app skeleton
- [x] Add `.env.example`
- [x] Add requirements file for backend

### Backend domain
- [x] Define data models for chat, order, shipping, refund
- [x] Add mock order data
- [x] Add mock shipping data
- [x] Add refund eligibility rules

### Tools
- [x] Implement `get_order`
- [x] Implement `check_shipping_status`
- [x] Implement `get_refund_eligibility`
- [x] Implement `submit_refund_request`

### Agent
- [x] Implement basic agent loop
- [x] Add tool definitions for the model
- [x] Add tool execution layer
- [x] Add final response synthesis
- [x] Add escalation path

### API
- [x] Implement `POST /chat`
- [x] Implement `GET /health`

### Frontend client
- [x] Create simple chat screen
- [x] Add message list UI
- [x] Add input field and send action
- [x] Add loading state
- [x] Add escalation state handling
- [x] Connect frontend to backend

### Demo readiness
- [x] Verify order status flow works end to end
- [x] Verify refund flow works end to end
- [x] Verify escalation flow works end to end

## P1 Tasks

### Reliability
- [x] Ensure business rules are handled outside the LLM
- [x] Add guardrails for unsupported requests
- [x] Add fallback response for tool failures
- [ ] Log tools used in each response

### Evaluation
- [x] Add 5 to 10 eval cases
- [x] Check correct tool selection
- [x] Check escalation behavior
- [x] Check refund policy correctness

### Documentation
- [x] Write architecture overview
- [x] Write demo walkthrough
- [x] Add screenshots or demo notes

## P2 Tasks

### UX polish
- [ ] Show intermediate agent status such as "Checking shipping"
- [ ] Add support event/timeline card UI
- [ ] Add simple conversation memory

### Engineering polish
- [ ] Add unit tests for policies
- [ ] Add unit tests for tools
- [ ] Add structured logging
- [ ] Add simple npm / Makefile scripts

## Suggested Build Order
1. Backend skeleton
2. Mock data and tools
3. Agent loop
4. Chat API
5. Frontend chat UI
6. Escalation and policy handling
7. Eval cases
8. Docs and polish