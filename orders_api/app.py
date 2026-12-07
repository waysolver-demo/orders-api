"""Orders: totals in cents, priced through shared_lib.money."""

from shared_lib.money import cents, format_cents


def create_order(order_id: str, prices: list[str]) -> dict[str, str]:
    total = sum(cents(p) for p in prices)
    return {"id": order_id, "total": format_cents(total)}


def handle(request: dict) -> dict:
    """The service's one route: POST /orders."""
    return create_order(request["id"], request["prices"])
