from models import Order

MOCK_ORDERS = {
    "12345": Order(
        order_id="12345",
        item="Wireless Headphones",
        amount=149.99,
        status="shipped",
        shipping_status="In transit, expected tomorrow"
    ),
    "67890": Order(
        order_id="67890",
        item="Mechanical Keyboard",
        amount=199.50,
        status="delivered",
        shipping_status="Delivered 3 days ago"
    ),
    "11111": Order(
        order_id="11111",
        item="Gaming Mouse",
        amount=59.99,
        status="processing",
        shipping_status="Preparing for shipment"
    ),
    "22222": Order(
        order_id="22222",
        item="Monitor Stand",
        amount=39.99,
        status="delivered",
        shipping_status="Delivered 45 days ago"
    )
}
