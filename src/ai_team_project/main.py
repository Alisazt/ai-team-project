#!/usr/bin/env python3

import os
from dotenv import load_dotenv
from .crew import AiTeamProjectCrew

# Загрузка переменных окружения
load_dotenv()

def run():
    """Функция для запуска через crewai run"""
    print("🚀 Тестовый запуск одного агента...")
    print("=" * 50)
    
    # Проверка наличия API ключа
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ Ошибка: Не найден OPENAI_API_KEY в .env файле!")
        print("💡 Добавьте свой ключ OpenRouter в файл .env:")
        print("OPENAI_API_KEY=your_openrouter_key_here")
        return
    
    print(f"✅ API ключ найден: {api_key[:10]}...")
    
    try:
        # Создание команды
        ai_team = AiTeamProjectCrew()
        print("✅ Команда создана")
        
        # Тестовый запрос
        test_input = {
            'user_request': 'Создать простое приложение для заметок с возможностью добавлять и удалять заметки'
        }
        
        print("🔄 Запуск агента переводчика...")
        result = ai_team.crew().kickoff(inputs=test_input)
        
        print("\n✅ Команда завершила работу!")
        print("📋 Результат:")
        print("-" * 50)
        print(result)
        
    except Exception as e:
        print(f"❌ Ошибка: {str(e)}")
        import traceback
        traceback.print_exc()

def main():
    """Интерактивный режим"""
    run()

if __name__ == "__main__":
    main()