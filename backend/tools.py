import json
import mock_data
from policies import check_refund_eligibility
from models import Order

def get_order(order_id: str) -> str:
    """Retrieve an order by its ID."""
    order = mock_data.MOCK_ORDERS.get(order_id)
    if not order:
        return json.dumps({"error": f"Order {order_id} not found."})
    return order.model_dump_json()

def check_shipping_status(order_id: str) -> str:
    """Retrieve shipping status for a specific order."""
    order = mock_data.MOCK_ORDERS.get(order_id)
    if not order:
        return json.dumps({"error": f"Order {order_id} not found."})
    return json.dumps({
        "order_id": order_id, 
        "shipping_status": order.shipping_status
    })

def get_refund_eligibility(order_id: str) -> str:
    """Check if an order is eligible for a refund."""
    eligibility = check_refund_eligibility(order_id)
    return eligibility.model_dump_json()

def submit_refund_request(order_id: str, reason: str) -> str:
    """Submit a refund request for an eligible order."""
    eligibility = check_refund_eligibility(order_id)
    if not eligibility.eligible:
         return json.dumps({
            "success": False, 
            "message": f"Refund not permitted: {eligibility.reason}"
        })
    return json.dumps({
        "success": True, 
        "message": f"Refund for order {order_id} submitted successfully. Please allow 3-5 business days."
    })

TOOLS_REGISTRY = {
    "get_order": get_order,
    "check_shipping_status": check_shipping_status,
    "get_refund_eligibility": get_refund_eligibility,
    "submit_refund_request": submit_refund_request
}
