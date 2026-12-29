import httpx


def customer_name(client: httpx.Client, customer_id: str) -> str:
    response = client.get(f"/customers/{customer_id}")
    response.raise_for_status()
    return str(response.json()["full_name"])


def customer_email(client: httpx.Client, customer_id: str) -> str:
    response = client.get(f"/customers/{customer_id}")
    response.raise_for_status()
    return str(response.json()["email"]).lower()


def customer_country(client: httpx.Client, customer_id: str) -> str:
    response = client.get(f"/customers/{customer_id}")
    response.raise_for_status()
    return str(response.json()["country"])
