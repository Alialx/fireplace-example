import httpx


def with_tax(client: httpx.Client, euros: float, country: str) -> float:
    response = client.get(f"/tax-rates/{country}")
    response.raise_for_status()
    return round(euros * (1 + float(response.json()["percent"]) / 100), 2)
