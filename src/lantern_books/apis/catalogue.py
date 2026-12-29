import httpx


def book_title(client: httpx.Client, isbn: str) -> str:
    response = client.get(f"/books/{isbn}")
    response.raise_for_status()
    return str(response.json()["title"])


def book_price(client: httpx.Client, isbn: str) -> float:
    """The price in euros, before tax."""
    response = client.get(f"/books/{isbn}")
    response.raise_for_status()
    return float(response.json()["price"])
