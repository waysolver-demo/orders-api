from orders_api.app import handle


def test_total():
    assert handle({"id": "o-1", "prices": ["1.50", "2.25"]}) == {"id": "o-1", "total": "3.75"}
