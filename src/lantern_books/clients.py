"""One HTTP client for each external API."""

from dataclasses import dataclass

import httpx

HOSTS = {
    "customers": "https://customers.example.com",
    "catalogue": "https://catalogue.example.com",
    "inventory": "https://inventory.example.com",
    "payments": "https://payments.example.com",
    "shipping": "https://shipping.example.com",
    "exchange": "https://exchange.example.com",
    "tax": "https://tax.example.com",
    "messages": "https://messages.example.com",
}


@dataclass(frozen=True)
class Clients:
    customers: httpx.Client
    catalogue: httpx.Client
    inventory: httpx.Client
    payments: httpx.Client
    shipping: httpx.Client
    exchange: httpx.Client
    tax: httpx.Client
    messages: httpx.Client


def connect(transport: httpx.BaseTransport | None = None) -> Clients:
    return Clients(
        **{
            name: httpx.Client(base_url=host, transport=transport, timeout=10)
            for name, host in HOSTS.items()
        }
    )
