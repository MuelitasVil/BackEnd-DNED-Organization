"""HTTP client for GAM user operations."""

from urllib.parse import quote

from fastapi import Request
from fastapi.responses import Response

from app.clients.gam.base_client import GamBaseClient


class GamUserClient:
    """Proxy the GAM user controller through the organizational service."""

    @staticmethod
    async def get_user(
        email: str,
        request: Request,
        *,
        quick: bool = False,
    ) -> Response:
        return await GamBaseClient.request(
            "GET",
            f"/gam-user/{quote(email, safe='')}",
            request,
            params={"quick": quick},
        )

    @staticmethod
    async def update_user(
        email: str,
        payload: dict,
        request: Request,
        *,
        preview: bool = False,
    ) -> Response:
        return await GamBaseClient.request(
            "PATCH",
            f"/gam-user/{quote(email, safe='')}",
            request,
            params={"preview": preview},
            json=payload,
        )

    @staticmethod
    async def update_user_ou(
        email: str,
        payload: dict,
        request: Request,
        *,
        preview: bool = False,
    ) -> Response:
        return await GamBaseClient.request(
            "PATCH",
            f"/gam-user/{quote(email, safe='')}/ou",
            request,
            params={"preview": preview},
            json=payload,
        )

    @staticmethod
    async def update_user_groups(
        email: str,
        payload: dict,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "PATCH",
            f"/gam-user/{quote(email, safe='')}/groups",
            request,
            json=payload,
        )

    @staticmethod
    async def update_user_licenses(
        email: str,
        payload: dict,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            f"/gam-user/{quote(email, safe='')}/licenses",
            request,
            json=payload,
        )

    @staticmethod
    async def get_user_quota(email: str, request: Request) -> Response:
        return await GamBaseClient.request(
            "POST",
            f"/gam-user/{quote(email, safe='')}/quota",
            request,
        )

    @staticmethod
    async def suspend_user(
        email: str,
        payload: dict,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            f"/gam-user/{quote(email, safe='')}/suspend",
            request,
            json=payload,
        )

    @staticmethod
    async def activate_user(
        email: str,
        payload: dict,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            f"/gam-user/{quote(email, safe='')}/activate",
            request,
            json=payload,
        )
