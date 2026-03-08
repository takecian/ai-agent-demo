from models import Order, RefundEligibility
import mock_data

def check_refund_eligibility(order_id: str) -> RefundEligibility:
    """
    Deterministic business logic to determine if an order is eligible for a refund.
    Rules:
    - Order must exist
    - Order must be delivered
    - In a real app, we'd check if delivery was within 30 days. Here we simulate 
      that order 22222 is too old.
    """
    order = mock_data.MOCK_ORDERS.get(order_id)
    if not order:
        return RefundEligibility(eligible=False, reason=f"Order {order_id} not found.")
    
    if order.status != "delivered":
        return RefundEligibility(
            eligible=False, 
            reason=f"Order must be delivered to be eligible for a refund. Current status is '{order.status}'."
        )
        
    if order.order_id == "22222":
         return RefundEligibility(
            eligible=False, 
            reason="Order was delivered more than 30 days ago. Refund window has expired."
        )
    
    return RefundEligibility(eligible=True)
