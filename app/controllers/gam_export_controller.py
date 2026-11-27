"""Public organizational API routes for GAM exports."""

from fastapi import APIRouter, Request
from fastapi.responses import Response

from app.clients.gam.gam_export_client import GamExportClient

router = APIRouter(prefix="/gam/exports", tags=["GAM Exports"])


@router.post(
    "/headquarters/{cod_headquarters}/{cod_period}",
    response_model=None,
)
async def export_for_headquarters(
    cod_headquarters: str,
    cod_period: str,
    request: Request,
) -> Response:
    return await GamExportClient.export_headquarters(
        cod_headquarters,
        cod_period,
        request,
    )
