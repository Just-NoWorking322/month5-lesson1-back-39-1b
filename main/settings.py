"""
Django settings for main project.
Главный файл конфигурации проекта.
"""

from pathlib import Path

# ==============================================================================
# 1. ПУТИ К ФАЙЛАМ ПРОЕКТА
# ==============================================================================
# BASE_DIR указывает на корень проекта: c:\...\40-1B 1-less 5-month
# Используется для путей к базе данных, статике и медиа-файлам независимо от ОС
BASE_DIR = Path(__file__).resolve().parent.parent


# ==============================================================================
# 2. БЕЗОПАСНОСТЬ И РЕЖИМ РАБОТЫ
# ==============================================================================
# Секретный ключ: используется для криптографической подписи кук, токенов и сессий
# ВНИМАНИЕ: На продакшене (боевом сервере) его нужно прятать в .env файл!
SECRET_KEY = 'django-insecure-d-em8(u)o&b7v4x(iv80#-4dvc5&aex3v*k%dgho^i8m@tq)tj'

# DEBUG:
# True  = режим разработки (показывает подробный желтый экран с ошибками)
# False = боевой режим (ошибки скрываются, отдается страница 500)
DEBUG = True

# Список разрешенных доменов/IP, с которых можно слать запросы к сайту.
# При DEBUG = True автоматически разрешены localhost и 127.0.0.1.
# При DEBUG = False обязательно указать свой домен: ['mysite.com', '127.0.0.1']
ALLOWED_HOSTS = []


# ==============================================================================
# 3. СПИСОК ПОДКЛЮЧЕННЫХ ПРИЛОЖЕНИЙ
# ==============================================================================
INSTALLED_APPS = [
    # Системные приложения Django:
    'django.contrib.admin',          # Панель администратора (/admin/)
    'django.contrib.auth',           # Пользователи, пароли, права доступа
    'django.contrib.contenttypes',   # Метаданные о типах моделей
    'django.contrib.sessions',       # Хранение сессий пользователей
    'django.contrib.messages',       # Всплывающие уведомления
    'django.contrib.staticfiles',    # Работа со статикой (CSS, JS)

    # Сторонние библиотеки:
    'rest_framework',                # Django Rest Framework (Web API)

    # Ваши собственные приложения:
    'api',
    'task',
    'books',
]


# ==============================================================================
# 4. ПРОМЕЖУТОЧНОЕ ПО (MIDDLEWARE)
# Фильтры, через которые проходит КАЖДЫЙ HTTP-запрос и ответ
# ==============================================================================
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',       # Читает куки сессий
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',                   # Защита от CSRF-атак
    'django.contrib.auth.middleware.AuthenticationMiddleware',     # Добавляет request.user
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Главный файл маршрутов (URL):
ROOT_URLCONF = 'main.urls'

# Настройки шаблонизатора HTML (Django Templates):
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Точка входа для синхронного веб-сервера (Gunicorn/uWSGI):
WSGI_APPLICATION = 'main.wsgi.application'


# ==============================================================================
# 5. БАЗА ДАННЫХ
# ==============================================================================
# По умолчанию используется файловая база SQLite (файл db.sqlite3)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


# ==============================================================================
# 6. ВАЛИДАЦИЯ ПАРОЛЕЙ ПОЛЬЗОВАТЕЛЕЙ
# ==============================================================================
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


# ==============================================================================
# 7. ИНТЕРНАЦИОНАЛИЗАЦИЯ И ВРЕМЯ
# ==============================================================================
LANGUAGE_CODE = 'en-us' # Можно сменить на 'ru-ru' для русской админки
TIME_ZONE = 'UTC'       # Часовой пояс (например: 'Asia/Bishkek' или 'Europe/Moscow')
USE_I18N = True         # Включить перевод
USE_TZ = True           # Сохранять даты с учетом часового пояса


# ==============================================================================
# 8. СТАТИЧЕСКИЕ И МЕДИА ФАЙЛЫ
# ==============================================================================
STATIC_URL = 'static/'

# При работе с загрузкой картинок (ImageField) обычно добавляют:
# MEDIA_URL = '/media/'
# MEDIA_ROOT = BASE_DIR / 'media'

