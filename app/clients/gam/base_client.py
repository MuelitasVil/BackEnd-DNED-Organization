"""Shared HTTP transport for requests to the private GAM service."""

import httpx
from fastapi import HTTPException, Request
from fastapi.responses import Response

from app.configuration.settings import settings


class GamBaseClient:
    """Provide a shared, authenticated HTTP transport to GAM."""

    _client = httpx.AsyncClient(
        timeout=httpx.Timeout(120.0, connect=10.0),
        limits=httpx.Limits(
            max_connections=20,
            max_keepalive_connections=10,
        ),
    )

    @classmethod
    async def request(
        cls,
        method: str,
        path: str,
        incoming_request: Request,
        *,
        params: dict | None = None,
        json: dict | None = None,
    ) -> Response:
        """Forward a request and preserve GAM's response status and body."""
        base_url = settings.WORKSPACE_MANAGER_URL.rstrip("/")
        target_url = f"{base_url}/{path.lstrip('/')}"
        authorization = incoming_request.headers.get("authorization")
        headers = {"Authorization": authorization} if authorization else {}

        try:
            gam_response = await cls._client.request(
                method=method,
                url=target_url,
                params=params,
                json=json,
                headers=headers,
            )
        except httpx.TimeoutException as exc:
            raise HTTPException(
                status_code=504,
                detail="GAM service request timed out",
            ) from exc
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=502,
                detail="GAM service is unavailable",
            ) from exc

        response_headers = {}
        content_type = gam_response.headers.get("content-type")
        if content_type:
            response_headers["content-type"] = content_type

        return Response(
            content=gam_response.content,
            status_code=gam_response.status_code,
            headers=response_headers,
        )
