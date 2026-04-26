import logging
from typing import Any, Type
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Article

logger = logging.getLogger('custom_logger')


@receiver(post_save, sender=Article)
def article_saved(
    sender: Type[Article],
    instance: Article,
    created: bool,
    **kwargs: Any
) -> None:
    """Обробляє сигнал після збереження статті.

    Args:
        sender (Type[Article]): Клас моделі, що відправив сигнал.
        instance (Article): Екземпляр статті.
        created (bool): True, якщо об'єкт створено, інакше False.
        **kwargs (Any): Додаткові аргументи сигналу.

    Returns:
        None
    """
    if created:
        logger.info(f'Article created: {instance.title}')
    else:
        logger.info(f'Article updated: {instance.title}')