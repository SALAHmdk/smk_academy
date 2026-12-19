import uuid

from conftest import token


def op(entity, eid, kind, payload, t):
    return {"opId": str(uuid.uuid4()), "entityType": entity, "entityId": eid, "op": kind, "payload": payload, "createdAt": t}


def test_health_and_openapi(client):
    assert client.get("/health").json()["status"] == "ok"
    spec = client.get("/openapi.json").json()
    assert "/v1/sync" in spec["paths"] and "/v1/auth/login" in spec["paths"]


def test_login_rejects_bad_password_and_rate_limits(client):
    assert client.post("/v1/auth/login", json={"email": "livreur@example.com", "password": "faux"}).status_code == 401
    assert client.post("/v1/auth/login", json={"email": "inconnu@example.com", "password": "faux"}).status_code == 401
    codes = [client.post("/v1/auth/login", json={"email": "livreur@example.com", "password": "faux"}).status_code for _ in range(6)]
    assert 429 in codes


def test_requires_token(client):
    assert client.post("/v1/sync", json={"deviceId": "d", "operations": []}).status_code == 401
    assert client.get("/v1/tours", headers={"Authorization": "Bearer pas-un-jeton"}).status_code == 401


def test_sync_is_idempotent_and_ordered(client):
    h = token(client)
    tour = {"id": "tour-0001", "name": "Tournée fictive", "dateEpochDay": 20805, "status": "PLANNED"}
    ops = [
        op("tour", "tour-0001", "upsert", tour, 1000),
        op("stop", "stop-0001", "upsert", {"id": "stop-0001", "tourId": "tour-0001", "addressLine": "1 rue Exemple", "sequence": 0, "lat": 48.85, "lng": 2.35}, 1001),
        op("stop", "stop-0002", "upsert", {"id": "stop-0002", "tourId": "tour-0001", "addressLine": "1 rue Exemple", "sequence": 1, "parcelRef": "P2"}, 1002),
    ]
    body = {"deviceId": "device-test", "operations": ops}
    r1 = client.post("/v1/sync", json=body, headers=h).json()
    assert sorted(r1["accepted"]) == sorted(o["opId"] for o in ops) and r1["rejected"] == []
    # Renvoi du même lot (réseau coupé avant l'accusé de réception) : accepté sans doublon.
    r2 = client.post("/v1/sync", json=body, headers=h).json()
    assert sorted(r2["accepted"]) == sorted(r1["accepted"])
    tours = client.get("/v1/tours", headers=h).json()
    assert len(tours) == 1 and [s["id"] for s in tours[0]["stops"]] == ["stop-0001", "stop-0002"]

    # Réorganisation puis écriture plus ancienne ignorée (dernière écriture gagnante).
    client.post("/v1/sync", json={"deviceId": "device-test", "operations": [
        op("tour", "tour-0001", "reorder", ["stop-0002", "stop-0001"], 2000),
        op("tour", "tour-0001", "upsert", {**tour, "name": "Ancien nom"}, 500),
    ]}, headers=h)
    tours = client.get("/v1/tours", headers=h).json()
    assert tours[0]["name"] == "Tournée fictive"
    assert [s["id"] for s in tours[0]["stops"]] == ["stop-0002", "stop-0001"]


def test_other_account_cannot_touch_data(client):
    h1, h2 = token(client), token(client, "autre@example.com")
    client.post("/v1/sync", json={"deviceId": "a", "operations": [op("tour", "tour-prive", "upsert", {"name": "Privée"}, 1)]}, headers=h1)
    r = client.post("/v1/sync", json={"deviceId": "b", "operations": [op("tour", "tour-prive", "upsert", {"name": "Piratée"}, 99)]}, headers=h2).json()
    assert r["accepted"] == [] and "autre compte" in r["rejected"][0]["reason"]
    assert all(t["name"] != "Piratée" for t in client.get("/v1/tours", headers=h1).json())
    assert client.get("/v1/tours", headers=h2).json() == []


def test_invalid_operations_are_rejected_not_crashing(client):
    h = token(client)
    r = client.post("/v1/sync", json={"deviceId": "d", "operations": [
        op("stop", "stop-orphan", "upsert", {"tourId": "inexistante"}, 1),
        op("stop", "stop-bad", "upsert", {"tourId": "tour-0001", "lat": 999, "lng": 2}, 2),
    ]}, headers=h).json()
    assert r["accepted"] == [] and len(r["rejected"]) == 2
    assert client.post("/v1/sync", json={"deviceId": "d", "operations": [{"opId": "x"}]}, headers=h).status_code == 422


def test_proof_strips_local_paths_and_accepts_files(client):
    h = token(client)
    proof = {"id": "proof-0001", "stopId": "stop-0001", "recipientName": "Réceptionnaire fictif", "photoPath": "/data/user/0/x.jpg"}
    r = client.post("/v1/sync", json={"deviceId": "d", "operations": [op("proof", "proof-0001", "upsert", proof, 3000)]}, headers=h).json()
    assert r["rejected"] == []
    exported = client.get("/v1/me/export", headers=h).json()
    assert exported["proofs"][0].get("photoPath") is None
    ok = client.post("/v1/proofs/proof-0001/files", files={"photo": ("p.jpg", b"\xff\xd8\xff\xe0fake", "image/jpeg")}, headers=h)
    assert ok.status_code == 200 and ok.json()["saved"] == ["photo"]
    bad = client.post("/v1/proofs/proof-0001/files", files={"photo": ("p.jpg", b"<script>", "image/jpeg")}, headers=h)
    assert bad.status_code == 415
    other = client.post("/v1/proofs/proof-0001/files", files={"photo": ("p.jpg", b"\xff\xd8\xff", "image/jpeg")}, headers=token(client, "autre@example.com"))
    assert other.status_code == 404


def test_optimize_unreachable_vroom_returns_502(client):
    h = token(client)
    r = client.post("/v1/optimize", json={"vehicles": [{"id": 1, "start_index": 0}], "jobs": [{"id": 1, "location_index": 1}]}, headers=h)
    assert r.status_code == 502


def test_near_requires_postgis_on_sqlite(client):
    assert client.get("/v1/stops/near?lat=48.85&lng=2.35", headers=token(client)).status_code == 501


def test_erase_my_data(client):
    h = token(client, "autre@example.com")
    client.post("/v1/sync", json={"deviceId": "b", "operations": [op("tour", "tour-a-effacer", "upsert", {"name": "X"}, 1)]}, headers=h)
    assert client.get("/v1/tours", headers=h).json()
    assert client.delete("/v1/me/data", headers=h).json() == {"erased": True}
    assert client.get("/v1/tours", headers=h).json() == []
