import uuid

# ── Tool schemas (JSON schema / Claude tool-use format) ──────────────────────

get_customer = {
    "name": "get_customer",
    "description": "Fetch a customer's account data (name, email, membership status) by customer ID. Use only for account-level information — not for order or transaction details.",
    "input_schema": {
        "type": "object",
        "properties": {
            "customer_id": {
                "type": "string",
                "description": "The unique customer identifier.",
            }
        },
        "required": ["customer_id"],
    },
}

lookup_order = {
    "name": "lookup_order",
    "description": "Fetch order details (line items, total, fulfillment status, estimated delivery) by order ID. Use to answer questions about a specific order; does not return customer account data.",
    "input_schema": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The unique order identifier.",
            }
        },
        "required": ["order_id"],
    },
}

process_refund = {
    "name": "process_refund",
    "description": "Execute a refund for an order. This is an irreversible write action — call it only after the customer has explicitly confirmed they want a refund. Do not use to check order status or refund eligibility.",
    "input_schema": {
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The order to refund.",
            },
            "amount": {
                "type": "number",
                "description": "Refund amount in USD.",
            },
        },
        "required": ["order_id", "amount"],
    },
}

escalate_to_human = {
    "name": "escalate_to_human",
    "description": "Transfer the conversation to a live human agent. Use when the issue is outside the scope of available tools, requires policy exceptions or managerial judgment, or when the customer explicitly asks for a human.",
    "input_schema": {
        "type": "object",
        "properties": {
            "reason": {
                "type": "string",
                "description": "Why the conversation is being escalated.",
            }
        },
        "required": ["reason"],
    },
}

TOOLS = [get_customer, lookup_order, process_refund, escalate_to_human]


# ── Mock handlers ────────────────────────────────────────────────────────────

def handle_get_customer(customer_id: str) -> dict:
    return {
        "customer_id": customer_id,
        "name": "Jane Smith",
        "email": "jane.smith@example.com",
        "status": "active",
        "member_since": "2022-03-15",
    }


def handle_lookup_order(order_id: str) -> dict:
    return {
        "order_id": order_id,
        "status": "shipped",
        "items": [{"sku": "WIDGET-42", "qty": 2, "unit_price": 19.99}],
        "total": 39.98,
        "created_at": "2026-04-30T10:22:00Z",
        "estimated_delivery": "2026-05-08",
    }


def handle_process_refund(order_id: str, amount: float) -> dict:
    return {
        "success": True,
        "refund_id": str(uuid.uuid4()),
        "order_id": order_id,
        "amount": amount,
        "estimated_days": 5,
    }


def handle_escalate_to_human(reason: str) -> dict:
    ticket_id = f"TKT-{uuid.uuid4().hex[:6].upper()}"
    print(f"[escalation] ticket={ticket_id} reason={reason!r}")
    return {
        "escalated": True,
        "ticket_id": ticket_id,
        "message": f"A human agent will follow up on ticket {ticket_id}.",
    }


HANDLERS = {
    "get_customer": lambda args: handle_get_customer(**args),
    "lookup_order": lambda args: handle_lookup_order(**args),
    "process_refund": lambda args: handle_process_refund(**args),
    "escalate_to_human": lambda args: handle_escalate_to_human(**args),
}
