"""Public organizational API routes for GAM-managed jobs."""

from typing import Any

from fastapi import APIRouter, Body, Request
from fastapi.responses import Response

from app.clients.gam.gam_job_client import GamJobClient

router = APIRouter(prefix="/gam/jobs", tags=["GAM Jobs"])


@router.post("/", response_model=None)
async def create_gam_job(
    request: Request,
    payload: dict[str, Any] = Body(...),
) -> Response:
    return await GamJobClient.create_job(payload, request)


@router.get("/{job_id}", response_model=None)
async def get_gam_job(job_id: str, request: Request) -> Response:
    return await GamJobClient.get_job(job_id, request)
