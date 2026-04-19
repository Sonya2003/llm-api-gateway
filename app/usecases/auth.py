from app.core.security import hash_password, verify_password, create_access_token
from app.core.errors import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    UserNotFoundError,
)
from app.repositories.users import UserRepository
from app.db.models import User

class AuthUseCase:
    def __init__(self, user_repo: UserRepository) -> None:
        self._user_repo = user_repo

    async def register(self, email: str, password: str, role: str = "user") -> User:
        existing_user = await self._user_repo.get_by_email(email)
        if existing_user:
            raise UserAlreadyExistsError()

        password_hash = hash_password(password)
        user = await self._user_repo.create(
            email=email,
            password_hash=password_hash,
            role=role,
        )
        return user

    async def login(self, email: str, password: str) -> dict:
        user = await self._user_repo.get_by_email(email)
        if not user:
            raise InvalidCredentialsError()

        if not verify_password(password, user.password_hash):
            raise InvalidCredentialsError()

        access_token = create_access_token(user_id=user.id, role=user.role)

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    async def get_profile(self, user_id: int) -> dict:
        user = await self._user_repo.get_by_id(user_id)
        if not user:
            raise UserNotFoundError()

        return {
            "id": user.id,
            "email": user.email,
            "role": user.role,
        }
