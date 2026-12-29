from typing import Any

import httpx


def take_payment(client: httpx.Client, order_id: str, euros: float) -> str:
    """Charge the customer and return the number of the payment."""
    response = client.post("/payments", json={"order": order_id, "euros": euros})
    response.raise_for_status()
    return str(response.json()["id"])


def _amount_value(payment: dict[str, Any]) -> float:
    """Read the amount from the old plain-number or the new object format."""
    amount = payment["amount"]
    if isinstance(amount, dict):
        return float(amount["value"])
    return float(amount)


def _failure_reason(payment: dict[str, Any]) -> str:
    """Read the failure reason from the old or the new key."""
    if "decline_reason" in payment:
        return str(payment["decline_reason"])
    return str(payment["failure_reason"])


def paid_amount(client: httpx.Client, payment_id: str) -> float:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    return round(_amount_value(response.json()), 2)


def is_paid(client: httpx.Client, payment_id: str) -> bool:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    return bool(response.json()["status"] == "succeeded")


def card_label(client: httpx.Client, payment_id: str) -> str:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    card = response.json()["card"]
    return f"{card['brand']} ending in {card['last4']}"
