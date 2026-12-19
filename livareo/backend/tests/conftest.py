import os
import tempfile

import pytest

_tmp = tempfile.mkdtemp()
os.environ["LIVAREO_DATABASE_URL"] = f"sqlite:///{_tmp}/test.db"
os.environ["LIVAREO_JWT_SECRET"] = "3f9a1c7e5b2d8f4a6c0e9b1d7a3f5c8e2b4d6f8a0c1e3b5d7f9a2c4e6b8d0f1a"
os.environ["LIVAREO_PROOFS_DIR"] = f"{_tmp}/proofs"

from fastapi.testclient import TestClient  # noqa: E402

from app.db import get_db, init_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models import User  # noqa: E402
from app.security import hash_password, limiter  # noqa: E402


@pytest.fixture(scope="session")
def client():
    init_db()
    db = next(get_db())
    for email in ("livreur@example.com", "autre@example.com"):
        db.add(User(email=email, password_hash=hash_password("motdepasse-fictif-123"), display_name="Compte fictif"))
    db.commit()
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def _reset_limiter():
    limiter.reset()


def token(client, email="livreur@example.com"):
    r = client.post("/v1/auth/login", json={"email": email, "password": "motdepasse-fictif-123"})
    assert r.status_code == 200, r.text
    return {"Authorization": f"Bearer {r.json()['access_token']}"}
