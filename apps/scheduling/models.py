"""Scheduling domain models. YOU write these by hand (see LEARNING.md, milestone 1).

Target models (start small, then extend):

Restaurant
    name, address, created_at
    manager -> FK to settings.AUTH_USER_MODEL (who may edit this restaurant's shifts)

Employee
    user       -> OneToOne/FK to settings.AUTH_USER_MODEL
    restaurant -> FK Restaurant (related_name="employees")
    role       -> models.TextChoices: COOK, PIZZAIOLO, WAITER, DELIVERY, ...
    is_active

Shift
    restaurant -> FK Restaurant
    employee   -> FK Employee, null=True (an unassigned shift is allowed)
    role, start, end (DateTimeField)
    Meta.constraints:
        CheckConstraint: end > start
    Meta.indexes: (restaurant, start)

Availability
    employee -> FK Employee
    weekday (0-6) or date, start_time, end_time
    Meta.constraints: UniqueConstraint(employee, date, start_time)

Questions to answer in NOTES.md while you build:
- Which on_delete did you choose for each FK, and why (CASCADE vs PROTECT vs SET_NULL)?
- Why settings.AUTH_USER_MODEL instead of importing User directly?
- Where does "two shifts of one employee must not overlap" belong: DB constraint, model
  clean(), serializer validate(), or a service function? (Hint: look up Postgres
  ExclusionConstraint in django.contrib.postgres.)
"""

from django.db import models  # noqa: F401
