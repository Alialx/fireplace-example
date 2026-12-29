from lantern_books.apis.catalogue import book_price
from lantern_books.apis.customers import customer_country
from lantern_books.apis.exchange import from_euros
from lantern_books.apis.inventory import copies_left
from lantern_books.apis.payments import take_payment
from lantern_books.apis.shipping import shipping_cost
from lantern_books.apis.tax import with_tax
from lantern_books.clients import Clients


class OutOfStock(Exception):
    pass


def total_in_euros(clients: Clients, customer_id: str, isbn: str) -> float:
    """The price of a book with tax and shipping."""
    country = customer_country(clients.customers, customer_id)
    price = with_tax(clients.tax, book_price(clients.catalogue, isbn), country)
    return round(price + shipping_cost(clients.shipping, country), 2)


def quote(clients: Clients, customer_id: str, isbn: str, currency: str) -> str:
    amount = from_euros(clients.exchange, total_in_euros(clients, customer_id, isbn), currency)
    return f"{amount:.2f} {currency}"


def place_order(clients: Clients, order_id: str, customer_id: str, isbn: str) -> str:
    """Take the payment for one book and return the number of the payment."""
    if copies_left(clients.inventory, isbn) < 1:
        raise OutOfStock(isbn)
    return take_payment(clients.payments, order_id, total_in_euros(clients, customer_id, isbn))
