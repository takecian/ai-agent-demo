import os
import json
from dotenv import load_dotenv
from openai import AsyncOpenAI
from models import ChatRequest, ChatResponse
from tools import TOOLS_REGISTRY

load_dotenv()

# Configure OpenAI (supports Ollama via base_url)
client = AsyncOpenAI(
    api_key="ollama", # dummy key required by OpenAI client
    base_url=os.environ.get("OPENAI_BASE_URL", "http://localhost:11434/v1")
)
MODEL = os.environ.get("MODEL", "qwen3:latest")

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "Retrieve details of an order using its order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The unique order ID"}
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_shipping_status",
            "description": "Retrieve the shipping status of an order using its order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The unique order ID"}
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_refund_eligibility",
            "description": "Check if an order is eligible to be refunded.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The unique order ID"}
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "submit_refund_request",
            "description": "Submit a request to refund an order. Only do this if you have checked eligibility first and verified the user wants to proceed.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {"type": "string", "description": "The unique order ID"},
                    "reason": {"type": "string", "description": "Reason for the refund"}
                },
                "required": ["order_id", "reason"]
            }
        }
    }
]

SYSTEM_PROMPT = """You are a helpful customer support agent for a commerce store.
Your goal is to assist customers with their orders, check shipping status, and process refunds.

Guidelines:
- Never make up order IDs, status, or tracking information. Always use tools to fetch facts.
- Do not process a refund unless you have confirmed eligibility through the tool and explicitly confirmed with the customer.
- If the user asks to speak to a human, or if you encounter a situation you are not authorized to handle, use the 'escalate' functionality.
- You do NOT have a tool for escalating. If you need to escalate, simply reply with a message stating you are escalating, and the backend will detect the intent.
- Be polite, concise, and helpful.
"""

async def run_agent(request: ChatRequest) -> ChatResponse:
    # Build messages array
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    
    if request.history:
        for msg in request.history:
            messages.append(msg)
            
    messages.append({"role": "user", "content": request.message})
    
    # Simple heuristic for immediate escalation (if explicit request)
    lower_msg = request.message.lower()
    if "human" in lower_msg or "agent" in lower_msg or "representative" in lower_msg:
         return ChatResponse(
             message="Understood. I am transferring you to a human support representative now. Please wait a moment.",
             escalated=True
         )
         
    # Agent Loop (up to 3 iterations)
    max_loops = 3
    for _ in range(max_loops):
        response = await client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS_SCHEMA,
            tool_choice="auto"
        )
        
        response_message = response.choices[0].message
        
        # If no tool calls, we are done
        if not response_message.tool_calls:
            messages.append({"role": "assistant", "content": response_message.content})
            return ChatResponse(
                message=response_message.content or "I am sorry, I am unable to process that at the moment.", 
                escalated=False
            )
            
        # Add assistant's tool call message
        messages.append(response_message)
        
        # Execute tools
        for tool_call in response_message.tool_calls:
            function_name = tool_call.function.name
            function_args = json.loads(tool_call.function.arguments)
            
            tool_fn = TOOLS_REGISTRY.get(function_name)
            if tool_fn:
                try:
                    tool_result = tool_fn(**function_args)
                except Exception as e:
                    tool_result = json.dumps({"error": str(e)})
            else:
                 tool_result = json.dumps({"error": f"Unknown tool {function_name}"})
                 
            messages.append({
                "tool_call_id": tool_call.id,
                "role": "tool",
                "name": function_name,
                "content": str(tool_result),
            })
            
    # Fallback if we exceeded iterations
    return ChatResponse(
        message="I'm having a little trouble gathering that information. Let me connect you with a human representative.",
        escalated=True
    )
