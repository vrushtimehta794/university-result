from app import app

def test_home():

    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200

    assert b"University Result Portal" in response.data


def test_result():

    client = app.test_client()

    response = client.get("/result")

    assert response.status_code == 200

    data = response.get_json()

    assert data["name"] == "Vrushti Mehta"

    assert data["status"] == "Pass"