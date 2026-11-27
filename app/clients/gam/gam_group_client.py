"""HTTP client for GAM group operations."""

from urllib.parse import quote

from fastapi import Request
from fastapi.responses import Response

from app.clients.gam.base_client import GamBaseClient


class GamGroupClient:
    """Proxy the GAM group controller through the organizational service."""

    @staticmethod
    async def create_group(group_email: str, request: Request) -> Response:
        return await GamBaseClient.request(
            "POST",
            f"/gam-group/create-group/{quote(group_email, safe='')}",
            request,
        )

    @staticmethod
    async def delete_group(group_email: str, request: Request) -> Response:
        return await GamBaseClient.request(
            "DELETE",
            f"/gam-group/delete-group/{quote(group_email, safe='')}",
            request,
        )

    @staticmethod
    async def add_user_member(
        user_email: str,
        group_email: str,
        role: str,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            "/gam-group/add-user-member-to-group/",
            request,
            params={
                "user_email": user_email,
                "group_email": group_email,
                "role": role,
            },
        )

    @staticmethod
    async def add_user_owner(
        user_email: str,
        group_email: str,
        role: str,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            "/gam-group/add-user-owner-to-group/",
            request,
            params={
                "user_email": user_email,
                "group_email": group_email,
                "role": role,
            },
        )

    @staticmethod
    async def update_units_by_headquarters(
        payload: dict,
        request: Request,
    ) -> Response:
        return await GamBaseClient.request(
            "POST",
            "/gam-group/update-all-units-by-headquarters",
            request,
            json=payload,
        )
