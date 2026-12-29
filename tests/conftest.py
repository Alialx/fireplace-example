"""Stands in for the eight APIs, so the tests need no network."""

import json
from typing import Any

import httpx
import pytest

from lantern_books.clients import Clients, connect

ANSWERS: dict[str, dict[str, Any]] = {
    "customers/c1": {
        "id": "c1",
        "full_name": "Sam Reed",
        "email": "Sam@Example.com",
        "country": "FR",
    },
    "books/111": {"isbn": "111", "title": "Winter Tales", "price": 20.0},
    "stock/111": {"isbn": "111", "quantity": 3, "warehouse": "Lyon"},
    "stock/222": {"isbn": "222", "quantity": 0, "warehouse": "Oslo"},
    "payments/p1": {
        "id": "p1",
        "amount": 25.5,
        "status": "succeeded",
        "card": {"brand": "Visa", "last4": "4242"},
        "failure_reason": "",
    },
    "payments/p2": {
        "id": "p2",
        "amount": 9.0,
        "status": "failed",
        "card": {"brand": "Visa", "last4": "0002"},
        "failure_reason": "card expired",
    },
    "shipments/s1": {"id": "s1", "tracking_number": "LB42", "delivery": {"eta": "2027-01-08"}},
    "shipping-prices/FR": {"country": "FR", "price": 4.5},
    "exchange-rates/GBP": {"currency": "GBP", "rate": 0.5},
    "tax-rates/FR": {"country": "FR", "percent": 5.0},
}


class Sent:
    """What the shop sent to an API."""

    def __init__(self) -> None:
        self.bodies: list[dict[str, Any]] = []

    def respond(self, request: httpx.Request) -> httpx.Response:
        path = request.url.path.strip("/")
        if request.method == "POST":
            self.bodies.append(json.loads(request.content))
            return httpx.Response(201, json={"id": f"{path}-1"})
        return httpx.Response(200, json=ANSWERS[path]) if path in ANSWERS else httpx.Response(404)


@pytest.fixture
def sent() -> Sent:
    return Sent()


@pytest.fixture
def clients(sent: Sent) -> Clients:
    return connect(httpx.MockTransport(sent.respond))
