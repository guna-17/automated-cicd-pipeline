from app import app


def test_home_route():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"My Automated CI/CD Pipeline is Working Successfully!" in response.data


def test_health_route():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "unhealthy"}


def test_invalid_route():
    client = app.test_client()
    response = client.get("/invalid")

    assert response.status_code == 404


def test_health_response_format():
    client = app.test_client()
    response = client.get("/health")

    assert response.is_json