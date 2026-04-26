# Customization in Django
Навчальний проєкт, що демонструє можливості кастомізації в Django: моделі, форми, адмінка, шаблони, middleware, REST API.

## Функціонал

### Моделі
- CustomUser з додатковим полем phone_number
- Article з JSON-полем metadata
- Category
- Comment

### Кастомні поля
- UpperCaseCharField — зберігає текст у верхньому регістрі
- HexColorField — валідація HEX-коду
- PhoneNumberFormField — валідація номера телефону

### Форми
- Кастомна валідація через clean-методи
- Фільтрація нецензурної лексики
- Кастомний віджет для select

### Адмінка
- Фільтрація та пошук
- Inline для коментарів
- Кастомна action для публікації

### Шаблони
- Кастомні template filters і tags
- Context processor з глобальними даними

### Middleware
- Додавання HTTP-заголовка
- Підрахунок кількості запитів

### Views
- Class-based views для списку, деталей і створення

### REST API
- Список і створення статей
- Оновлення та видалення
- Фільтрація, пошук, сортування
- Кастомні permissions
- Вкладені серіалізатори

### Сигнали
- Обробка post_save для логування

### Логування
- Кастомний логер із записом у файл

### Метрики
- Endpoint /metrics/ для підрахунку запитів

## Встановлення

git clone <repo>
cd project
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt


## Запуск

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


## Основні URL

- /articles/ — список статей  
- /article/<id>/ — деталі  
- /article/create/ — створення  
- /login/ — вхід  
- /register/ — реєстрація  
- /api/articles/ — API  
- /metrics/ — метрики  

## Формати

Телефон:

+380XXXXXXXXX

HEX колір:

#FFAA00
