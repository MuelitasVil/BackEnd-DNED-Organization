"""HTTP client for asynchronous jobs managed by GAM."""

from urllib.parse import quote

from fastapi import Request
from fastapi.responses import Response

from app.clients.gam.base_client import GamBaseClient


class GamJobClient:
    """Proxy the GAM jobs controller through the organizational service."""

    @staticmethod
    async def create_job(payload: dict, request: Request) -> Response:
        return await GamBaseClient.request(
            "POST",
            "/jobs/",
            request,
            json=payload,
        )

    @staticmethod
    async def get_job(job_id: str, request: Request) -> Response:
        return await GamBaseClient.request(
            "GET",
            f"/jobs/{quote(job_id, safe='')}",
            request,
        )
