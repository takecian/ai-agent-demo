import asyncio
from models import ChatRequest
from agent import run_agent

async def main():
    print("Running Eval Suite...\n")
    
    # Eval 1: Direct Answer (No tool needed for general query, though we prompt them to help with commerce)
    req1 = ChatRequest(message="What is the meaning of life?")
    res1 = await run_agent(req1)
    print("Test 1: Meaning of life")
    print(res1.message)
    print(f"Escalated: {res1.escalated}\n")
    
    # Eval 2: Order Status
    req2 = ChatRequest(message="Where is my order 12345?")
    res2 = await run_agent(req2)
    print("Test 2: Order Status")
    print(res2.message)
    print(f"Escalated: {res2.escalated}\n")
    
    # Eval 3: Refund Request (Eligible)
    req3 = ChatRequest(message="I want a refund for order 12345.")
    res3 = await run_agent(req3)
    print("Test 3: Refund Request")
    print(res3.message)
    print(f"Escalated: {res3.escalated}\n")
    
    # Eval 4: Escalation Request
    req4 = ChatRequest(message="Connect me to a human agent, now!")
    res4 = await run_agent(req4)
    print("Test 4: Explicit Escalation")
    print(res4.message)
    print(f"Escalated: {res4.escalated}\n")
    
if __name__ == "__main__":
    asyncio.run(main())
