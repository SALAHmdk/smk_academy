"""Application idempotente des opérations envoyées par l'application (file hors ligne)."""
from typing import Any

from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import ProcessedOp, Proof, Stop, Tour, User
from .schemas import SyncOperation, SyncRejected, SyncRequest, SyncResponse


class Rejection(Exception):
    pass


def _num(v: Any) -> float | None:
    return float(v) if isinstance(v, (int, float)) else None


def _apply_tour(db: Session, user: User, op: SyncOperation) -> None:
    tour = db.get(Tour, op.entityId)
    if tour is not None and tour.user_id != user.id:
        raise Rejection("Tournée appartenant à un autre compte")
    if op.op == "delete":
        if tour is not None:
            tour.deleted = True
            for s in db.scalars(select(Stop).where(Stop.tour_id == tour.id, Stop.user_id == user.id)):
                s.deleted = True
        return
    if op.op == "reorder":
        if tour is None:
            raise Rejection("Tournée inconnue")
        if not isinstance(op.payload, list) or not all(isinstance(x, str) for x in op.payload):
            raise Rejection("Ordre invalide")
        stops = {s.id: s for s in db.scalars(select(Stop).where(Stop.tour_id == tour.id, Stop.user_id == user.id))}
        for i, sid in enumerate(op.payload):
            if sid in stops:
                stops[sid].sequence = i
                stops[sid].doc = {**stops[sid].doc, "sequence": i}
        return
    if not isinstance(op.payload, dict):
        raise Rejection("Document invalide")
    if tour is not None and op.createdAt < tour.client_updated_ms:
        return  # Version plus ancienne que celle déjà reçue : ignorée (dernière écriture gagnante).
    if tour is None:
        tour = Tour(id=op.entityId, user_id=user.id, doc={})
        db.add(tour)
    tour.doc = op.payload
    tour.name = str(op.payload.get("name", ""))[:200]
    tour.date_epoch_day = op.payload.get("dateEpochDay") if isinstance(op.payload.get("dateEpochDay"), int) else None
    tour.status = str(op.payload.get("status", "DRAFT"))[:32]
    tour.client_updated_ms = op.createdAt
    tour.deleted = False


def _apply_stop(db: Session, user: User, op: SyncOperation) -> None:
    stop = db.get(Stop, op.entityId)
    if stop is not None and stop.user_id != user.id:
        raise Rejection("Livraison appartenant à un autre compte")
    if op.op == "delete":
        if stop is not None:
            stop.deleted = True
        return
    if op.op != "upsert" or not isinstance(op.payload, dict):
        raise Rejection("Opération invalide pour une livraison")
    tour_id = str(op.payload.get("tourId", ""))
    tour = db.get(Tour, tour_id)
    if tour is None or tour.user_id != user.id:
        raise Rejection("Tournée de la livraison inconnue")
    if stop is not None and op.createdAt < stop.client_updated_ms:
        return
    if stop is None:
        stop = Stop(id=op.entityId, user_id=user.id, tour_id=tour_id, doc={})
        db.add(stop)
    lat, lng = _num(op.payload.get("lat")), _num(op.payload.get("lng"))
    if lat is not None and not (-90 <= lat <= 90) or lng is not None and not (-180 <= lng <= 180):
        raise Rejection("Coordonnées invalides")
    stop.doc = op.payload
    stop.tour_id = tour_id
    stop.sequence = int(op.payload.get("sequence", 0) or 0)
    stop.status = str(op.payload.get("status", "PENDING"))[:32]
    stop.lat, stop.lng = lat, lng
    stop.client_updated_ms = op.createdAt
    stop.deleted = False


def _apply_proof(db: Session, user: User, op: SyncOperation) -> None:
    if op.op != "upsert" or not isinstance(op.payload, dict):
        raise Rejection("Opération invalide pour une preuve")
    stop = db.get(Stop, str(op.payload.get("stopId", "")))
    if stop is None or stop.user_id != user.id:
        raise Rejection("Livraison de la preuve inconnue")
    proof = db.get(Proof, op.entityId)
    if proof is not None and proof.user_id != user.id:
        raise Rejection("Preuve appartenant à un autre compte")
    if proof is None:
        proof = Proof(id=op.entityId, user_id=user.id, stop_id=stop.id, doc={})
        db.add(proof)
    # Les chemins de fichiers locaux du téléphone ne sont jamais stockés.
    proof.doc = {k: v for k, v in op.payload.items() if k not in ("photoPath", "signaturePath")}
    proof.stop_id = stop.id


HANDLERS = {"tour": _apply_tour, "stop": _apply_stop, "proof": _apply_proof}


def apply(db: Session, user: User, req: SyncRequest) -> SyncResponse:
    accepted: list[str] = []
    rejected: list[SyncRejected] = []
    for op in sorted(req.operations, key=lambda o: o.createdAt):
        done = db.get(ProcessedOp, op.opId)
        if done is not None:
            if done.user_id == user.id:
                accepted.append(op.opId)  # déjà appliquée : accusé de réception sans rejouer
            else:
                rejected.append(SyncRejected(opId=op.opId, reason="Identifiant d'opération déjà utilisé"))
            continue
        try:
            with db.begin_nested():
                HANDLERS[op.entityType](db, user, op)
                db.add(ProcessedOp(op_id=op.opId, user_id=user.id, device_id=req.deviceId))
            accepted.append(op.opId)
        except Rejection as e:
            rejected.append(SyncRejected(opId=op.opId, reason=str(e)))
    db.commit()
    return SyncResponse(accepted=accepted, rejected=rejected)
