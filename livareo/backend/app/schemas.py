"""Schémas d'échange (OpenAPI généré automatiquement sur /docs)."""
from typing import Any, Literal

from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=256)


class TokenResponse(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
    expires_in: int


class Me(BaseModel):
    email: str
    display_name: str


class SyncOperation(BaseModel):
    opId: str = Field(min_length=8, max_length=64)
    entityType: Literal["tour", "stop", "proof"]
    entityId: str = Field(min_length=1, max_length=64)
    op: Literal["upsert", "delete", "reorder"]
    payload: Any
    createdAt: int


class SyncRequest(BaseModel):
    deviceId: str = Field(min_length=1, max_length=64)
    operations: list[SyncOperation]


class SyncRejected(BaseModel):
    opId: str
    reason: str


class SyncResponse(BaseModel):
    accepted: list[str]
    rejected: list[SyncRejected] = []


class OptimizeRequest(BaseModel):
    """Requête au format VROOM (https://github.com/VROOM-Project/vroom/blob/master/docs/API.md)."""
    vehicles: list[dict[str, Any]] = Field(min_length=1, max_length=20)
    jobs: list[dict[str, Any]] = Field(default_factory=list)
    shipments: list[dict[str, Any]] = Field(default_factory=list)
    matrices: dict[str, Any] | None = None
