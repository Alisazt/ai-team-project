#!/usr/bin/env bash

echo "=== ПОЛНАЯ СТРУКТУРА ПРОЕКТА ==="
find . -not -path './.venv*' -not -path './__pycache__*' -not -name '*.pyc' | \
sort | \
sed 's|^\./||' | \
while read item; do
    if [ -d "./$item" ]; then
        level=$(echo "$item" | tr -cd '/' | wc -c)
        indent=$(printf "%*s" $((level*2)) "")
        echo "${indent}📁 $item/"
    else
        level=$(echo "$item" | tr -cd '/' | wc -c)
        indent=$(printf "%*s" $((level*2)) "")
        filename=$(basename "$item")
        echo "${indent}  📄 $filename"
    fi
done