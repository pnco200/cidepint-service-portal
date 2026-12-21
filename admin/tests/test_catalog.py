from src.web import create_app


def test_catalog_search():
    client = create_app("testing").test_client()
    response = client.get("/api/services/search?q=Algebra&type=ANALISIS&per_page=1")

    assert response.status_code == 200
    page = response.get_json()
    assert page["page"] == 1
    assert page["per_page"] == 1
    assert page["total"] >= 1
    service, = page["data"]
    assert "Algebra" in service["key_words"]
    assert service["type"] == "Análisis"

    detail = client.get(f"/api/services/{service['id']}").get_json()
    assert detail["institution_id"] == service["institution_id"]
    assert detail["name"] == service["name"]


def test_personal_requests_require_login():
    client = create_app("testing").test_client()
    assert client.get("/api/me/requests-paginated").status_code == 401
