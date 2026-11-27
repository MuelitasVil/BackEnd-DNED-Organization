"""Public organizational API routes for GAM group operations."""

from typing import Any

from fastapi import APIRouter, Body, Request
from fastapi.responses import Response

from app.clients.gam.gam_group_client import GamGroupClient

router = APIRouter(prefix="/gam/groups", tags=["GAM Groups"])


@router.post("/create-group/{group_email}", response_model=None)
async def create_gam_group(group_email: str, request: Request) -> Response:
    return await GamGroupClient.create_group(group_email, request)


@router.delete("/delete-group/{group_email}", response_model=None)
async def delete_gam_group(group_email: str, request: Request) -> Response:
    return await GamGroupClient.delete_group(group_email, request)


@router.post("/add-user-member-to-group/", response_model=None)
async def add_user_member_to_group(
    request: Request,
    user_email: str,
    group_email: str,
    role: str,
) -> Response:
    return await GamGroupClient.add_user_member(
        user_email,
        group_email,
        role,
        request,
    )


@router.post("/add-user-owner-to-group/", response_model=None)
async def add_user_owner_to_group(
    request: Request,
    user_email: str,
    group_email: str,
    role: str,
) -> Response:
    return await GamGroupClient.add_user_owner(
        user_email,
        group_email,
        role,
        request,
    )


@router.post("/update-all-units-by-headquarters", response_model=None)
async def update_all_units_by_headquarters(
    request: Request,
    payload: dict[str, Any] = Body(...),
) -> Response:
    return await GamGroupClient.update_units_by_headquarters(
        payload,
        request,
    )
