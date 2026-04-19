from typing import Optional
from app.repositories.chat_messages import ChatMessageRepository
from app.services.openrouter_client import OpenRouterClient


class ChatUseCase:
    def __init__(
            self,
            chat_repo: ChatMessageRepository,
            openrouter_client: OpenRouterClient,
    ) -> None:
        self._chat_repo = chat_repo
        self._openrouter_client = openrouter_client

    async def ask(
            self,
            user_id: int,
            prompt: str,
            system: Optional[str] = None,
            max_history: int = 10,
            temperature: float = 0.7,
    ) -> str:

        messages = []

        if system:
            messages.append({"role": "system", "content": system})

        history = await self._chat_repo.get_last_messages(
            user_id=user_id,
            limit=max_history,
        )

        for msg in history:
            messages.append({"role": msg.role, "content": msg.content})

        messages.append({"role": "user", "content": prompt})

        await self._chat_repo.add_message(
            user_id=user_id,
            role="user",
            content=prompt,
        )

        answer = await self._openrouter_client.chat_completion(
            messages=messages,
            temperature=temperature,
        )

        await self._chat_repo.add_message(
            user_id=user_id,
            role="assistant",
            content=answer,
        )

        return answer

    async def get_history(self, user_id: int) -> list[dict]:
        messages = await self._chat_repo.get_last_messages(
            user_id=user_id,
            limit=1000,
        )

        return [
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at,
            }
            for msg in messages
        ]

    async def clear_history(self, user_id: int) -> None:
        await self._chat_repo.delete_user_history(user_id)
