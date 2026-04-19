import httpx
from typing import List, Dict
from app.core.config import settings
from app.core.errors import OpenRouterError

class OpenRouterClient:
    def __init__(self) -> None:
        self.base_url = settings.openrouter_base_url
        self.api_key = settings.openrouter_api_key
        self.site_url = settings.openrouter_site_url
        self.app_name = settings.openrouter_app_name
        self.model = settings.openrouter_model

    async def chat_completion(
            self,
            messages: List[Dict[str, str]],
            temperature: float = 0.7,
            max_tokens: int = 1000,
    ) -> str:

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "HTTP-Referer": self.site_url,
            "X-Title": self.app_name,
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    f"{self.base_url}/chat/completions",
                    headers=headers,
                    json=payload,
                    timeout=30.0,
                )

                if response.status_code != 200:
                    error_detail = response.text
                    try:
                        error_json = response.json()
                        error_detail = error_json.get("error", {}).get("message", response.text)
                    except Exception:
                        pass

                    raise OpenRouterError(
                        f"OpenRouter API error (status {response.status_code}): {error_detail}"
                    )

                data = response.json()
                return data["choices"][0]["message"]["content"]

            except httpx.TimeoutException:
                raise OpenRouterError("OpenRouter request timed out")
            except httpx.RequestError as e:
                raise OpenRouterError(f"OpenRouter request failed: {str(e)}")
            except (KeyError, IndexError) as e:
                raise OpenRouterError(f"Unexpected response format from OpenRouter: {str(e)}")
