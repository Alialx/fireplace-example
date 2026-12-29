import httpx


def from_euros(client: httpx.Client, euros: float, currency: str) -> float:
    if currency == "EUR":
        return round(euros, 2)
    response = client.get(f"/exchange-rates/{currency}")
    response.raise_for_status()
    converted: float = euros * response.json()["rate"]
    return round(converted, 2)
