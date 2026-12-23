from fastapi.testclient import TestClient

from app.main import BASE, app


def test_reject_empty_domain_label():
    response = TestClient(app).post(
        BASE,
        headers={"X-Role": "seller", "X-Actor": "QA"},
        json={"seller_name": "Demo", "tax_id": "0012345678", "email": "shop@example..ru"},
    )
    assert response.status_code == 422
    assert response.json()["error"] == "invalid_data"
