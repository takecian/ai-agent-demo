# TASKS.md

## Priority Legend
- P0: must have
- P1: should have
- P2: nice to have

## P0 Tasks

### Project setup
- [ ] Create repository structure
- [ ] Add backend FastAPI app skeleton
- [ ] Add frontend React + TypeScript app skeleton
- [ ] Add `.env.example`
- [ ] Add requirements file for backend

### Backend domain
- [ ] Define data models for chat, order, shipping, refund
- [ ] Add mock order data
- [ ] Add mock shipping data
- [ ] Add refund eligibility rules

### Tools
- [ ] Implement `get_order`
- [ ] Implement `check_shipping_status`
- [ ] Implement `get_refund_eligibility`
- [ ] Implement `submit_refund_request`

### Agent
- [ ] Implement basic agent loop
- [ ] Add tool definitions for the model
- [ ] Add tool execution layer
- [ ] Add final response synthesis
- [ ] Add escalation path

### API
- [ ] Implement `POST /chat`
- [ ] Implement `GET /health`

### Frontend client
- [ ] Create simple chat screen
- [ ] Add message list UI
- [ ] Add input field and send action
- [ ] Add loading state
- [ ] Add escalation state handling
- [ ] Connect frontend to backend

### Demo readiness
- [ ] Verify order status flow works end to end
- [ ] Verify refund flow works end to end
- [ ] Verify escalation flow works end to end

## P1 Tasks

### Reliability
- [ ] Ensure business rules are handled outside the LLM
- [ ] Add guardrails for unsupported requests
- [ ] Add fallback response for tool failures
- [ ] Log tools used in each response

### Evaluation
- [ ] Add 5 to 10 eval cases
- [ ] Check correct tool selection
- [ ] Check escalation behavior
- [ ] Check refund policy correctness

### Documentation
- [ ] Write architecture overview
- [ ] Write demo walkthrough
- [ ] Add screenshots or demo notes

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