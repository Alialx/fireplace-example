from lantern_books.apis.catalogue import book_title
from lantern_books.apis.customers import customer_email, customer_name
from lantern_books.apis.messages import send_email
from lantern_books.apis.payments import card_label, paid_amount
from lantern_books.apis.shipping import delivery_date, tracking_number
from lantern_books.clients import Clients


def receipt(clients: Clients, customer_id: str, isbn: str, payment_id: str) -> str:
    name = customer_name(clients.customers, customer_id)
    title = book_title(clients.catalogue, isbn)
    amount = paid_amount(clients.payments, payment_id)
    card = card_label(clients.payments, payment_id)
    return f"Hello {name}, you paid {amount:.2f} EUR for {title} with your {card}."


def send_receipt(clients: Clients, customer_id: str, isbn: str, payment_id: str) -> str:
    body = receipt(clients, customer_id, isbn, payment_id)
    to = customer_email(clients.customers, customer_id)
    return send_email(clients.messages, to, "Your receipt", body)


def send_shipping_update(clients: Clients, customer_id: str, shipment_id: str) -> str:
    number = tracking_number(clients.shipping, shipment_id)
    date = delivery_date(clients.shipping, shipment_id)
    to = customer_email(clients.customers, customer_id)
    return send_email(clients.messages, to, "On its way", f"Parcel {number} arrives on {date}.")
