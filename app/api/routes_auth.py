from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from app.schemas.auth import RegisterRequest, TokenResponse
from app.schemas.user import UserPublic
from app.usecases.auth import AuthUseCase
from app.core.errors import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    UserNotFoundError,
)
from app.api.deps import get_auth_usecase, get_current_user_id

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserPublic)
async def register(
    request: RegisterRequest,
    auth_usecase: AuthUseCase = Depends(get_auth_usecase),
):

    try:
        user = await auth_usecase.register(
            email=request.email,
            password=request.password,
        )
        return UserPublic(
            id=user.id,
            email=user.email,
            role=user.role,
        )
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=409, detail=e.detail)


@router.post("/login", response_model=TokenResponse)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    auth_usecase: AuthUseCase = Depends(get_auth_usecase),
):

    try:
        result = await auth_usecase.login(
            email=form_data.username,
            password=form_data.password,
        )
        return TokenResponse(
            access_token=result["access_token"],
            token_type=result["token_type"],
        )
    except InvalidCredentialsError as e:
        raise HTTPException(status_code=401, detail=e.detail)


@router.get("/me", response_model=UserPublic)
async def get_profile(
    user_id: int = Depends(get_current_user_id),
    auth_usecase: AuthUseCase = Depends(get_auth_usecase),
):

    try:
        profile = await auth_usecase.get_profile(user_id)
        return UserPublic(
            id=profile["id"],
            email=profile["email"],
            role=profile["role"],
        )
    except UserNotFoundError as e:
        raise HTTPException(status_code=404, detail=e.detail)
