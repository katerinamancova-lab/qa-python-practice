from src.api_client import ApiClient

def test_login_success():
    api = ApiClient()

    resp = api.post("/api/login", json={
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    })

    assert resp.status_code == 200
    data = resp.json()
    assert "token" in data
    assert isinstance(data["token"], str)
    assert len(data["token"]) > 0


def test_login_missing_password():
    api = ApiClient()

    resp = api.post("/api/login", json={
        "email": "eve.holt@reqres.in"
    })

    assert resp.status_code == 400
    data = resp.json()
    assert "error" in data