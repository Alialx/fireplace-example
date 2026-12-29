import httpx


def send_email(client: httpx.Client, to: str, subject: str, body: str) -> str:
    """Send an email and return its number."""
    response = client.post("/emails", json={"to": to, "subject": subject, "body": body})
    response.raise_for_status()
    return str(response.json()["id"])
