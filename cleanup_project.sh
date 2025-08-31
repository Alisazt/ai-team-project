#!/bin/bash
echo "=== ОЧИСТКА СТРУКТУРЫ ПРОЕКТА ==="

# Создаем backup
echo "1. Создание backup..."
mkdir -p .backup_$(date +%Y%m%d_%H%M%S)
cp -r src/ .backup_*/

# Убеждаемся, что папка tests существует  
mkdir -p tests/

# Перемещаем тестовые файлы
echo "2. Перемещение тестовых файлов..."
[ -f "src/ai_team_project/test_openrouter.py" ] && mv src/ai_team_project/test_openrouter.py tests/ && echo "  ✅ test_openrouter.py перемещен"
[ -f "src/ai_team_project/test_openrouter_fixed.py" ] && mv src/ai_team_project/test_openrouter_fixed.py tests/ && echo "  ✅ test_openrouter_fixed.py перемещен"  
[ -f "src/ai_team_project/openrouter_config.py" ] && mv src/ai_team_project/openrouter_config.py tests/ && echo "  ✅ openrouter_config.py перемещен"

# Удаляем дубли
echo "3. Удаление дублей..."
[ -f "pyproject-old.toml" ] && rm pyproject-old.toml && echo "  ✅ pyproject-old.toml удален"

# Очистка кэша
find . -name "__pycache__" -type d -not -path './.venv*' -exec rm -rf {} + 2>/dev/null
find . -name "*.pyc" -not -path './.venv*' -delete 2>/dev/null

echo "4. ✅ Очистка завершена!"
