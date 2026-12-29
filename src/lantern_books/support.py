"""What the support team sees. Resources are looked up by the name they are filed under."""

import httpx

from lantern_books.apis.payments import _failure_reason

RESOURCES = {"payment": "payments", "parcel": "shipments"}


def record_address(kind: str, identifier: str) -> str:
    return "/".join(["", RESOURCES[kind], identifier])


def payment_problem(client: httpx.Client, payment_id: str) -> str:
    """Why a card payment failed. The address is only known when this runs."""
    address = record_address("payment", payment_id)
    response = client.get(address)
    response.raise_for_status()
    payment = response.json()
    if payment["status"] == "succeeded":
        return "The payment went through."
    return f"The payment failed: {_failure_reason(payment)}."


def greeting(agent: str) -> str:
    return f"You're talking to {agent}. How can I help?"
