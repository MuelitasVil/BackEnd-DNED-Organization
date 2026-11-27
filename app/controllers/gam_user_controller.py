"""Public organizational API routes for GAM user operations."""

from typing import Any

from fastapi import APIRouter, Body, Request
from fastapi.responses import Response

from app.clients.gam.gam_user_client import GamUserClient

router = APIRouter(prefix="/gam/users", tags=["GAM Users"])


@router.get("/{email}", response_model=None)
async def get_gam_user(
    email: str,
    request: Request,
    quick: bool = False,
) -> Response:
    return await GamUserClient.get_user(email, request, quick=quick)


@router.patch("/{email}", response_model=None)
async def patch_gam_user(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(...),
    preview: bool = False,
) -> Response:
    return await GamUserClient.update_user(
        email,
        payload,
        request,
        preview=preview,
    )


@router.patch("/{email}/ou", response_model=None)
async def patch_gam_user_ou(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(...),
    preview: bool = False,
) -> Response:
    return await GamUserClient.update_user_ou(
        email,
        payload,
        request,
        preview=preview,
    )


@router.patch("/{email}/groups", response_model=None)
async def patch_gam_user_groups(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(...),
) -> Response:
    return await GamUserClient.update_user_groups(email, payload, request)


@router.post("/{email}/licenses", response_model=None)
async def post_gam_user_licenses(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(...),
) -> Response:
    return await GamUserClient.update_user_licenses(email, payload, request)


@router.post("/{email}/quota", response_model=None)
async def post_gam_user_quota(email: str, request: Request) -> Response:
    return await GamUserClient.get_user_quota(email, request)


@router.post("/{email}/suspend", response_model=None)
async def post_gam_user_suspend(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(...),
) -> Response:
    return await GamUserClient.suspend_user(email, payload, request)


@router.post("/{email}/activate", response_model=None)
async def post_gam_user_activate(
    email: str,
    request: Request,
    payload: dict[str, Any] = Body(default_factory=dict),
) -> Response:
    return await GamUserClient.activate_user(email, payload, request)
