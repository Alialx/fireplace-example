import httpx


def take_payment(client: httpx.Client, order_id: str, euros: float) -> str:
    """Charge the customer and return the number of the payment."""
    response = client.post("/payments", json={"order": order_id, "euros": euros})
    response.raise_for_status()
    return str(response.json()["id"])


def paid_amount(client: httpx.Client, payment_id: str) -> float:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    amount: float = response.json()["amount"]
    return round(amount, 2)


def is_paid(client: httpx.Client, payment_id: str) -> bool:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    return bool(response.json()["status"] == "succeeded")


def card_label(client: httpx.Client, payment_id: str) -> str:
    response = client.get(f"/payments/{payment_id}")
    response.raise_for_status()
    card = response.json()["card"]
    return f"{card['brand']} ending in {card['last4']}"
