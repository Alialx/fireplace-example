from typing import Any

import pytest

from lantern_books.checkout import OutOfStock, place_order, quote, total_in_euros
from lantern_books.clients import Clients


def test_total_includes_tax_and_shipping(clients: Clients) -> None:
    assert total_in_euros(clients, "c1", "111") == 25.5


def test_quote_in_another_currency(clients: Clients) -> None:
    assert quote(clients, "c1", "111", "GBP") == "12.75 GBP"
    assert quote(clients, "c1", "111", "EUR") == "25.50 EUR"


def test_an_order_is_paid(clients: Clients, sent: Any) -> None:
    assert place_order(clients, "o1", "c1", "111") == "payments-1"
    assert sent.bodies == [{"order": "o1", "euros": 25.5}]


def test_a_book_that_is_sold_out_is_not_charged(clients: Clients, sent: Any) -> None:
    with pytest.raises(OutOfStock):
        place_order(clients, "o1", "c1", "222")
    assert sent.bodies == []
