from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_chat_returns_answer() -> None:
    response = client.post(
        "/chat",
        json={"message": "Hello"},
    )

    assert response.status_code == 200
    assert response.json() == {
        "answer": "Received your message: Hello"
    }


def test_chat_rejects_empty_message() -> None:
    response = client.post(
        "/chat",
        json={"message": ""},
    )

    assert response.status_code == 422
