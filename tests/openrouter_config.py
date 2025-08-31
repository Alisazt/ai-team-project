import os
from litellm import completion

def test_openrouter_connection():
    """Тестирование подключения к OpenRouter"""
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ OPENAI_API_KEY не найден")
        return False
        
    print(f"✅ API ключ: {api_key[:10]}...")
    
    try:
        response = completion(
            model="openrouter/auto",
            messages=[{"role": "user", "content": "Привет!"}],
            api_key=api_key,
            base_url="https://openrouter.ai/api/v1",
            headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "AI Team Project"
            }
        )
        print("✅ Подключение к OpenRouter работает!")
        return True
    except Exception as e:
        print(f"❌ Ошибка подключения: {e}")
        return False

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()
    test_openrouter_connection()