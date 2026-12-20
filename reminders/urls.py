from django.urls import path
from .views import reminder_list, reminder_mark_read

urlpatterns = [
<<<<<<< HEAD
    path("", reminder_list, name="reminder_list"),
    path(
        "<int:reminder_id>/read/",
        reminder_mark_read,
        name="reminder_mark_read",
    ),
]
=======
    path('', reminder_list, name='reminder_list'),
    path('<int:reminder_id>/read/', reminder_mark_read, name='reminder_mark_read'),
]
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
