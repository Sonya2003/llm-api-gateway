class AppError(Exception):
    def __init__(self, detail: str = "Internal server error"):
        self.detail = detail
        super().__init__(detail)


class UserAlreadyExistsError(AppError):
    def __init__(self) -> None:
        super().__init__(detail = "Пользователь с таким email уже существует.")


class InvalidCredentialsError(AppError):
    def __init__(self) -> None:
        super().__init__(detail = "Неверный email или пароль.")


class InvalidOrExpiredTokenError(AppError):
    def __init__(self) -> None:
        super().__init__(detail = "Невалидный или просроченный токен.")


class UserNotFoundError(AppError):
    def __init__(self) -> None:
        super().__init__(detail = "Пользователь не найден.")


class PermissionDeniedError(AppError):
    def __init__(self) -> None:
        super().__init__(detail = "Недостаточно прав для выполнения действия.")


class OpenRouterError(AppError):
    def __init__(self, message: str = "Ошибка при обращении к OpenRouter"):
        super().__init__(detail = message)
