"""API Livaréo (FastAPI). Documentation OpenAPI : /docs et /openapi.json. © SMKTECH."""
import os
import re
import secrets
from contextlib import asynccontextmanager
from pathlib import Path

import httpx
from fastapi import Depends, FastAPI, File, HTTPException, Request, UploadFile, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import delete, select, text
from sqlalchemy.orm import Session

from . import __version__
from .config import get_settings
from .db import get_db, init_db
from .models import ProcessedOp, Proof, Stop, Tour, User
from .schemas import LoginRequest, Me, OptimizeRequest, SyncRequest, SyncResponse, TokenResponse
from .security import create_token, current_user, limiter, verify_password
from .sync import apply


@asynccontextmanager
async def lifespan(_: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="API Livaréo",
    version=__version__,
    description="Synchronisation, preuves de livraison et optimisation (VROOM) pour l'application Livaréo. © SMKTECH — Tous droits réservés.",
    lifespan=lifespan,
)
if get_settings().cors_origins:
    app.add_middleware(CORSMiddleware, allow_origins=get_settings().cors_origins, allow_methods=["GET", "POST", "DELETE"], allow_headers=["Authorization", "Content-Type"])


@app.middleware("http")
async def security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response


@app.get("/health", tags=["système"])
def health(db: Session = Depends(get_db)) -> dict:
    db.execute(text("SELECT 1"))
    return {"status": "ok", "version": __version__}


@app.post("/v1/auth/login", response_model=TokenResponse, tags=["authentification"])
def login(body: LoginRequest, request: Request, db: Session = Depends(get_db)) -> TokenResponse:
    s = get_settings()
    ip = request.client.host if request.client else "?"
    if not limiter.check(f"{ip}|{body.email.lower()}", s.login_attempts_per_minute):
        raise HTTPException(status.HTTP_429_TOO_MANY_REQUESTS, "Trop de tentatives, réessayez dans une minute")
    user = db.scalar(select(User).where(User.email == body.email.lower()))
    if not verify_password(body.password, user.password_hash if user else None) or user is None or not user.active:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Identifiants incorrects")
    return TokenResponse(access_token=create_token(user), expires_in=s.jwt_ttl_hours * 3600)


@app.get("/v1/me", response_model=Me, tags=["compte"])
def me(user: User = Depends(current_user)) -> Me:
    return Me(email=user.email, display_name=user.display_name)


@app.post("/v1/sync", response_model=SyncResponse, tags=["synchronisation"])
def sync(body: SyncRequest, user: User = Depends(current_user), db: Session = Depends(get_db)) -> SyncResponse:
    if len(body.operations) > get_settings().max_sync_operations:
        raise HTTPException(status.HTTP_413_REQUEST_ENTITY_TOO_LARGE, "Trop d'opérations dans un lot")
    return apply(db, user, body)


@app.get("/v1/tours", tags=["tournées"])
def list_tours(user: User = Depends(current_user), db: Session = Depends(get_db)) -> list[dict]:
    tours = db.scalars(select(Tour).where(Tour.user_id == user.id, Tour.deleted.is_(False)).order_by(Tour.date_epoch_day.desc())).all()
    stops = db.scalars(select(Stop).where(Stop.user_id == user.id, Stop.deleted.is_(False))).all()
    by_tour: dict[str, list[dict]] = {}
    for s in sorted(stops, key=lambda s: s.sequence):
        by_tour.setdefault(s.tour_id, []).append(s.doc)
    return [{**t.doc, "stops": by_tour.get(t.id, [])} for t in tours]


@app.get("/v1/stops/near", tags=["tournées"])
def stops_near(lat: float, lng: float, radius_m: int = 200, user: User = Depends(current_user), db: Session = Depends(get_db)) -> list[dict]:
    """Livraisons proches d'un point (PostGIS) : historique d'une adresse, regroupements."""
    if db.get_bind().dialect.name != "postgresql":
        raise HTTPException(status.HTTP_501_NOT_IMPLEMENTED, "Nécessite PostGIS")
    radius_m = max(1, min(radius_m, 5_000))
    rows = db.execute(text(
        "SELECT doc FROM stops WHERE user_id = :u AND NOT deleted AND geom IS NOT NULL "
        "AND ST_DWithin(geom, ST_SetSRID(ST_MakePoint(:lng, :lat), 4326)::geography, :r) LIMIT 200"
    ), {"u": user.id, "lat": lat, "lng": lng, "r": radius_m}).scalars().all()
    return list(rows)


_SAFE_ID = re.compile(r"^[A-Za-z0-9-]{8,64}$")


@app.post("/v1/proofs/{proof_id}/files", tags=["preuves"])
async def upload_proof_files(
    proof_id: str,
    photo: UploadFile | None = File(default=None),
    signature: UploadFile | None = File(default=None),
    user: User = Depends(current_user),
    db: Session = Depends(get_db),
) -> dict:
    """Photo (JPEG) et signature (PNG) d'une preuve déjà synchronisée. Taille limitée, type vérifié."""
    if not _SAFE_ID.match(proof_id):
        raise HTTPException(400, "Identifiant invalide")
    proof = db.get(Proof, proof_id)
    if proof is None or proof.user_id != user.id:
        raise HTTPException(404, "Preuve inconnue")
    s = get_settings()
    folder = Path(s.proofs_dir) / str(user.id)
    folder.mkdir(parents=True, exist_ok=True)
    saved = {}
    for field, up, magic, ext in (("photo", photo, (b"\xff\xd8\xff",), "jpg"), ("signature", signature, (b"\x89PNG",), "png")):
        if up is None:
            continue
        data = await up.read(s.max_proof_bytes + 1)
        if len(data) > s.max_proof_bytes:
            raise HTTPException(413, f"Fichier {field} trop volumineux")
        if not data.startswith(magic):
            raise HTTPException(415, f"Format de {field} non accepté")
        name = f"{proof_id}_{field}_{secrets.token_hex(4)}.{ext}"
        (folder / name).write_bytes(data)
        os.chmod(folder / name, 0o600)
        saved[field] = name
    if "photo" in saved:
        proof.photo_file = saved["photo"]
    if "signature" in saved:
        proof.signature_file = saved["signature"]
    db.commit()
    return {"saved": sorted(saved)}


@app.post("/v1/optimize", tags=["optimisation"])
async def optimize(body: OptimizeRequest, user: User = Depends(current_user)) -> dict:
    """Relais vers le serveur VROOM interne : le téléphone ne connaît jamais son adresse ni ses accès."""
    s = get_settings()
    if len(body.jobs) + len(body.shipments) > s.max_optimize_jobs:
        raise HTTPException(413, "Trop d'arrêts pour une seule optimisation")
    try:
        async with httpx.AsyncClient(timeout=60) as client:
            r = await client.post(s.vroom_url, json=body.model_dump(exclude_none=True))
    except httpx.HTTPError:
        raise HTTPException(502, "Serveur d'optimisation injoignable") from None
    if r.status_code >= 500:
        raise HTTPException(502, "Erreur du serveur d'optimisation")
    return r.json()


@app.get("/v1/me/export", tags=["compte"])
def export_my_data(user: User = Depends(current_user), db: Session = Depends(get_db)) -> dict:
    """Droit d'accès et de portabilité (RGPD)."""
    return {
        "account": {"email": user.email, "display_name": user.display_name, "created_at": user.created_at.isoformat()},
        "tours": [t.doc for t in db.scalars(select(Tour).where(Tour.user_id == user.id))],
        "stops": [s.doc for s in db.scalars(select(Stop).where(Stop.user_id == user.id))],
        "proofs": [p.doc for p in db.scalars(select(Proof).where(Proof.user_id == user.id))],
    }


@app.delete("/v1/me/data", tags=["compte"])
def erase_my_data(user: User = Depends(current_user), db: Session = Depends(get_db)) -> dict:
    """Droit à l'effacement : supprime tournées, livraisons, preuves et fichiers du compte."""
    for model in (Proof, Stop, Tour, ProcessedOp):
        db.execute(delete(model).where(model.user_id == user.id))
    db.commit()
    folder = Path(get_settings().proofs_dir) / str(user.id)
    if folder.is_dir():
        for f in folder.iterdir():
            f.unlink(missing_ok=True)
    return {"erased": True}
