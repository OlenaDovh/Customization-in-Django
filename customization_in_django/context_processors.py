from typing import Dict, Any
from django.http import HttpRequest

from .models import Category


def global_data(request: HttpRequest) -> Dict[str, Any]:
    """Додає глобальні дані до контексту шаблонів.

    Args:
        request (HttpRequest): HTTP-запит.

    Returns:
        Dict[str, Any]: Словник із глобальними даними для шаблонів.
    """
    return {
        'site_title': 'Customization in Django',
        'all_categories': Category.objects.values('id', 'name')[:10],
    }