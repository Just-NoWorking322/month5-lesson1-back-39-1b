"""
МИГРАЦИЯ 0001_initial.py

Что такое миграция:
Миграция — это «система контроля версий» (как Git) для структуры базы данных.
Она переводит ваши классы из models.py в реальные SQL-команды (CREATE TABLE, ALTER TABLE).

Как это работает:
1. Вы изменили models.py.
2. Команда `makemigrations` сравнивает код модели с предыдущими миграциями и создает новый файл миграции.
3. Команда `migrate` выполняет команды из этого файла в реальной базе данных (db.sqlite3 / PostgreSQL).
"""

from django.db import migrations, models


class Migration(migrations.Migration):

    # Флаг initial = True означает, что это самая первая, начальная миграция для этого приложения.
    initial = True

    # dependencies: Список миграций, которые ДОЛЖНЫ выполниться ДО этой.
    # Если в модели есть ForeignKey на User, здесь будет зависимость от ('auth', '0001_initial').
    dependencies = [
    ]

    # operations: Список действий, которые будут применены к базе данных при команде `python manage.py migrate`.
    operations = [
        migrations.CreateModel(
            name='Books', # Имя таблицы в БД (по умолчанию будет books_books)
            fields=[
                # id — первичный ключ (Primary Key), Django создает его автоматически
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=255)),
                ('author', models.CharField(max_length=255)),
                ('price', models.DecimalField(decimal_places=2, max_digits=10)),
            ],
        ),
    ]

