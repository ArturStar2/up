Проект "Мастер Пол"
Django-приложение для управления партнерами компании, занимающейся производством и реализацией продукции через партнерскую сеть. 
Проект включает в себя систему учета партнеров, отслеживание истории продаж и расчет индивидуальных скидок.

Начало работы
Эти инструкции предоставят вам копию проекта и помогут запустить на вашем локальном компьютере для разработки и тестирования.

Необходимые условия
Что нужно для установки программного обеспечения и как его установить:

Python 3.8 или выше

PostgreSQL 12 или выше

DBeaver (для просмотра базы данных)

Git (для клонирования репозитория)

Установка:

Клонируйте репозиторий проекта

git clone https://github.com/your-username/master_pol.git
cd master_pol
Создайте виртуальное окружение и активируйте его:

python -m venv venv
# Для Windows:
venv\Scripts\activate
# Для Linux/Mac:
source venv/bin/activate
Установите зависимости

pip install django
pip install psycopg2-binary
Настройте базу данных PostgreSQL в файле settings.py

python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'master_pol',
        'USER': 'postgres',
        'PASSWORD': 'ВАШ ПАРОЛЬ',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

Выполните миграции базы данных:

python manage.py makemigrations
python manage.py migrate

Запустите сервер разработки:

python manage.py runserver
Откройте приложение в браузере:

http://127.0.0.1:8000/

Авторы
Arthur - Initial work - ArturStar2