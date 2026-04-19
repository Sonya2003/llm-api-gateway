# LLM API Gateway

Защищённое API для работы с большой языковой моделью через OpenRouter с JWT-аутентификацией и историей сообщений.

### 1. Установка `uv` (если ещё не установлен)
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Или через pip
pip install uv
```
### 2. Клонирвоание репозитория
```bash
git clone https://github.com/Sonya2003/llm-api-gateway.git
cd llm-api-gateway
```
### 3. Настройка вирутального окружения
```
uv venv                 
source .venv/bin/activate  # активация (Linux/macOS)
.venv\Scripts\activate   # активация (Windows)
```
### 4. Установка зависимостей
```
uv pip install -r requirements.txt
```
### 5. Настройка переменных окружения
```
cp .env.example .env
```
### 6. Запуск сервера
```
uv run python app.py
# или
python app.py
```

### Пример работы

Регистрация пользователя:
![img.png](screenshots/img.png)

Логин и получение JWT:
![img_1.png](screenshots/img_1.png)

Авторизация через Swagger:
![img_2.png](screenshots/img_2.png)

Вызов POST /chat:
![img_3.png](screenshots/img_3.png)

Получение истории через GET /chat/history:
![img_4.png](screenshots/img_4.png)

Удаление истории через DELETE /chat/history:
![img_5.png](screenshots/img_5.png)

