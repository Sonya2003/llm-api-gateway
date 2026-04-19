from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import AsyncSessionLocal
from app.core.security import decode_access_token
from app.core.errors import InvalidOrExpiredTokenError
from app.repositories.users import UserRepository
from app.usecases.auth import AuthUseCase
from app.usecases.chat import ChatUseCase
from app.services.openrouter_client import OpenRouterClient
from app.repositories.chat_messages import ChatMessageRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login", auto_error=False)

async def get_db_session() -> AsyncSession:
    async with AsyncSessionLocal() as session:
        yield session

async def get_user_repository(
        session: AsyncSession = Depends(get_db_session),
) -> UserRepository:
    return UserRepository(session)

async def get_chat_repository(
        session: AsyncSession = Depends(get_db_session),
) -> ChatMessageRepository:
    return ChatMessageRepository(session)

async def get_auth_usecase(
        user_repo: UserRepository = Depends(get_user_repository),
) -> AuthUseCase:
    return AuthUseCase(user_repo)

async def get_chat_usecase(
        chat_repo: ChatMessageRepository = Depends(get_chat_repository),
) -> ChatUseCase:
    openrouter_client = OpenRouterClient()
    return ChatUseCase(chat_repo, openrouter_client)

async def get_current_user_id(
        token: str = Depends(oauth2_scheme),
) -> int:

    if not token:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated",
            headers={"WWW-Authenticate": "Bearer"},
        )

    try:
        payload = decode_access_token(token)
        user_id_str = payload.get("sub")

        if not user_id_str:
            raise HTTPException(
                status_code=401,
                detail="Invalid token payload",
                headers={"WWW-Authenticate": "Bearer"},
            )

        return int(user_id_str)

    except InvalidOrExpiredTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid user_id in token",
            headers={"WWW-Authenticate": "Bearer"},
        )
