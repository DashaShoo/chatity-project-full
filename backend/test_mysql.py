# test_mysql.py
import os
import django
from django.db import connection

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        print(f"✅ Подключение к MySQL успешно! Результат: {result}")
        
        # Проверяем, есть ли наша база
        cursor.execute("SHOW DATABASES LIKE 'charity_db'")
        db_exists = cursor.fetchone()
        if db_exists:
            print("✅ База данных 'charity_db' существует")
        else:
            print("❌ База данных 'charity_db' не найдена")
            
except Exception as e:
    print(f"❌ Ошибка подключения: {e}")