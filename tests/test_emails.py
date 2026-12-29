from typing import Any

from lantern_books.clients import Clients
from lantern_books.emails import receipt, send_receipt, send_shipping_update


def test_receipt(clients: Clients) -> None:
    expected = "Hello Sam Reed, you paid 25.50 EUR for Winter Tales with your Visa ending in 4242."
    assert receipt(clients, "c1", "111", "p1") == expected


def test_receipt_is_sent_to_the_customer(clients: Clients, sent: Any) -> None:
    assert send_receipt(clients, "c1", "111", "p1") == "emails-1"
    assert sent.bodies[0]["to"] == "sam@example.com"


def test_shipping_update(clients: Clients, sent: Any) -> None:
    send_shipping_update(clients, "c1", "s1")
    assert sent.bodies[0]["body"] == "Parcel LB42 arrives on 2027-01-08."
