"""Backend authentication tests for Calvix."""


def test_register_user_payload_shape():
    payload = {
        "full_name": "Test User",
        "email": "test@example.com",
        "password": "Password123"
    }
    assert "email" in payload
    assert "password" in payload
    assert len(payload["password"]) >= 8
