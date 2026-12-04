from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Project user model.

    Empty on purpose: Django recommends a custom user model from day one, because swapping
    it after the first migration is very hard. Add fields here later (e.g. phone,
    telegram_chat_id for shift notifications).
    """
