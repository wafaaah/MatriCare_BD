from django.urls import path

from MatriCare_BD.appointments import views
from .views import record_list
urlpatterns = [
    path('', record_list, name='record_list'),
    path("care-plan/", views.care_plan, name="care_plan"),
    path("vaccinations/<int:vaccination_id>/remind/",
    views.vaccination_reminder,
    name="vaccination_reminder",
    ),
]
