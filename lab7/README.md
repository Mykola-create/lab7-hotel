# Документація до lab7_hotel

## Як запустити проєкт

1. Клонувати репозиторій
2. Перейти до папки lab7
3. Запуск програми:

- python app.py

4. Запуск тестів Unit-тести:

-  python test_app.py

5. Запуск тестів Doctest:

- python -m doctest app.py

## Як налаштувати Git Hook

1. Перейти в кореневу папку .git за шляхом:

- cd .git/hooks

2. Створити файл pre-commit та додати до нього скрипт:

```
#!/bin/sh
echo "Перевірка коду за допомогою flake8..."
flake8 lab7/app.py lab7/test_app.py
if [ $? -ne 0 ]; then
    echo "Помилка: flake8 знайшов проблеми у коді. Коміт скасовано."
    exit 1
fi
echo "Перевірка пройшла успішно."
exit 0
```

3. Робимо файл виконуваним:

- chmod +x .git/hooks/pre-commit
