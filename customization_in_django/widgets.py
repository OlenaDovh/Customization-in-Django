from typing import Optional, Dict, Any
from django.forms.widgets import Select


class CustomSelectWidget(Select):
    """Кастомний віджет select з додатковими CSS-класами."""

    def __init__(self, attrs: Optional[Dict[str, Any]] = None) -> None:
        """Ініціалізує віджет та додає кастомні CSS-класи.

        Args:
            attrs (Optional[Dict[str, Any]]): Атрибути HTML-елемента.

        Returns:
            None
        """
        attrs = attrs or {}
        attrs.update({'class': 'form-select custom-select'})
        super().__init__(attrs)