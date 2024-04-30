cd ./admin_panel
flask --app main run --debug

-- Сбор локалей
pybabel extract -F babel.cfg -o messages.pot .

-- Упаковка локалей в нужный формат
pybabel compile -d translations

-- Инициализация миграций
flask --app main db init

-- Первая миграция
flask --app main db migrate -m "Initial migration"

-- Переход к миграции
flask --app main db upgrade
