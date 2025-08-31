#!/usr/bin/env python3

from openai import OpenAI
import os
from dotenv import load_dotenv

# Загрузка переменных окружения
load_dotenv()

def test_model(client, model_name):
    """Тест конкретной модели"""
    try:
        print(f"🔄 Тестирование {model_name}...")
        
        completion = client.chat.completions.create(
            extra_headers={
                "HTTP-Referer": "http://localhost",
                "X-Title": "AI Team Project",
            },
            model=model_name,
            messages=[
                {
                    "role": "user", 
                    "content": "Привет! Ответь кратко одним словом: работаешь?"
                }
            ],
            max_tokens=50
        )
        
        response = completion.choices[0].message.content
        print(f"✅ {model_name}: {response}")
        return True
        
    except Exception as e:
        print(f"❌ {model_name}: {e}")
        return False

def test_openrouter_models():
    """Тестирование нескольких бесплатных моделей"""
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        print("❌ OPENAI_API_KEY не найден в .env файле!")
        return
        
    print(f"✅ API ключ найден: {api_key[:15]}...")
    
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )
    
    # Список бесплатных моделей для тестирования
    free_models = [
        "microsoft/phi-3-mini-128k-instruct:free",
        "mistralai/mistral-7b-instruct:free", 
        "huggingfaceh4/zephyr-7b-beta:free",
        "openchat/openchat-7b:free",
        "gryphe/mythomist-7b:free",
        "undi95/toppy-m-7b:free",
        "openrouter/auto",  # автовыбор модели
        "google/gemma-7b-it:free"
    ]
    
    working_models = []
    
    for model in free_models:
        if test_model(client, model):
            working_models.append(model)
    
    print(f"\n📋 Итого работающих моделей: {len(working_models)}")
    for model in working_models:
        print(f"  ✅ {model}")
    
    if working_models:
        print(f"\n🎯 Рекомендуется использовать: {working_models[0]}")
        return working_models[0]
    else:
        print("\n❌ Ни одна бесплатная модель не работает")
        return None

if __name__ == "__main__":
    working_model = test_openrouter_models()