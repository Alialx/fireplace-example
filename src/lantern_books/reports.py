from collections.abc import Iterable

from lantern_books.apis.inventory import copies_left, warehouse_of
from lantern_books.apis.payments import is_paid, paid_amount
from lantern_books.clients import Clients


def revenue(clients: Clients, payment_ids: Iterable[str]) -> float:
    """What came in from the payments that succeeded, in euros."""
    paid = [number for number in payment_ids if is_paid(clients.payments, number)]
    return round(sum(paid_amount(clients.payments, number) for number in paid), 2)


def books_to_reorder(clients: Clients, isbns: Iterable[str], minimum: int = 5) -> list[str]:
    return [
        f"{isbn} ({warehouse_of(clients.inventory, isbn)})"
        for isbn in isbns
        if copies_left(clients.inventory, isbn) < minimum
    ]
