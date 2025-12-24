from src.api_client import ApiClient

def test_get_users_page_2():
    api = ApiClient()

    resp = api.get("/api/users", params={"page": 2})

    assert resp.status_code == 200

    data = resp.json()
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0

    # Проверим, что у первого пользователя есть нужные поля
    user = data["data"][0]
    assert "id" in user
    assert "email" in user
    assert "first_name" in user
    assert "last_name" in user

# Сервер ответил 200

# Пришёл JSON

# В JSON есть data (список пользователей)

# У пользователя есть ключевые поля