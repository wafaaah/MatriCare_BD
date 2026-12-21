# reminders/urls.py

from django.urls import path
from . import views


urlpatterns = [
    path("", views.reminder_list, name="reminder_list"),
    path(
        "medication/<int:medication_id>/add/",
        views.medication_reminder_add,
        name="medication_reminder_add",
    ),
    path(
        "<int:reminder_id>/read/",
        views.reminder_mark_read,
        name="reminder_mark_read",
    ),
]