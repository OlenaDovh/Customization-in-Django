from django import template
from django.forms import BoundField

register = template.Library()


@register.filter
def cut_chars(value: str, count: int = 50) -> str:
    """Обрізає рядок до заданої кількості символів.

    Args:
        value (str): Вхідний текст.
        count (int, optional): Максимальна кількість символів. За замовчуванням 50.

    Returns:
        str: Обрізаний рядок з "..." якщо довжина перевищує ліміт.
    """
    value = str(value)
    count = int(count)
    return value[:count] + ('...' if len(value) > count else '')


@register.simple_tag
def app_name() -> str:
    """Повертає назву застосунку.

    Returns:
        str: Назва застосунку.
    """
    return 'Customization in Django'


@register.filter(name='add_class')
def add_class(field: BoundField, css: str) -> str:
    """Додає CSS-клас до віджета поля форми.

    Args:
        field (BoundField): Поле форми Django.
        css (str): CSS-клас, який потрібно додати.

    Returns:
        str: Відрендерене поле з доданим CSS-класом.
    """
    return field.as_widget(attrs={"class": css})