import os
from dotenv import load_dotenv
from litellm import completion

# Явно указываем путь к .env файлу
load_dotenv('.env')

print("🔍 Проверка переменных окружения:")
api_key = os.getenv("OPENROUTER_API_KEY")
if api_key:
    print(f"✅ OPENROUTER_API_KEY найден: {api_key[:15]}...")
else:
    print("❌ OPENROUTER_API_KEY не найден")
    exit(1)

# Установим переменные для LiteLLM
os.environ["OPENROUTER_API_KEY"] = api_key

try:
    print("🔄 Тестирование подключения...")
    response = completion(
        model="openrouter/mistralai/mistral-7b-instruct:free",
        messages=[{"role": "user", "content": "Привет, работаешь?"}],
        max_tokens=20
    )
    print("✅ OpenRouter работает правильно!")
    print(f"Ответ: {response.choices[0].message.content}")
except Exception as e:
    print(f"❌ Ошибка: {e}")