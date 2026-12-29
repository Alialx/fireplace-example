import httpx


def copies_left(client: httpx.Client, isbn: str) -> int:
    response = client.get(f"/stock/{isbn}")
    response.raise_for_status()
    return int(response.json()["quantity"])


def warehouse_of(client: httpx.Client, isbn: str) -> str:
    response = client.get(f"/stock/{isbn}")
    response.raise_for_status()
    return str(response.json()["warehouse"])
