from django.urls import path
from .views import reminder_add, reminder_list, reminder_mark_read

urlpatterns = [
    path("", reminder_list, name="reminder_list"),
    path("add/", reminder_add, name="reminder_add"),
    path(
        "<int:reminder_id>/read/",
        reminder_mark_read,
        name="reminder_mark_read",
    ),
]