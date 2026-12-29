from lantern_books.clients import Clients
from lantern_books.reports import books_to_reorder, revenue
from lantern_books.support import greeting, payment_problem


def test_a_failed_payment_is_explained(clients: Clients) -> None:
    assert payment_problem(clients.payments, "p2") == "The payment failed: card expired."


def test_a_successful_payment_has_no_problem(clients: Clients) -> None:
    assert payment_problem(clients.payments, "p1") == "The payment went through."


def test_revenue_only_counts_successful_payments(clients: Clients) -> None:
    assert revenue(clients, ["p1", "p2"]) == 25.5


def test_books_to_reorder(clients: Clients) -> None:
    assert books_to_reorder(clients, ["111", "222"], minimum=2) == ["222 (Oslo)"]


def test_greeting() -> None:
    assert greeting("Kim") == "You're talking to Kim. How can I help?"
