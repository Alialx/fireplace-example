import httpx


def tracking_number(client: httpx.Client, shipment_id: str) -> str:
    response = client.get(f"/shipments/{shipment_id}")
    response.raise_for_status()
    return str(response.json()["tracking_number"])


def delivery_date(client: httpx.Client, shipment_id: str) -> str:
    response = client.get(f"/shipments/{shipment_id}")
    response.raise_for_status()
    return str(response.json()["delivery"]["eta"])


def shipping_cost(client: httpx.Client, country: str) -> float:
    response = client.get(f"/shipping-prices/{country}")
    response.raise_for_status()
    return float(response.json()["price"])
