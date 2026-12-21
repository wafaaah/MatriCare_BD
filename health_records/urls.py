# health_records/urls.py

from django.urls import path

from .views import care_plan, record_list, vaccination_reminder


urlpatterns = [
    path("", record_list, name="record_list"),
    path("care-plan/", care_plan, name="care_plan"),
    path(
        "vaccinations/<int:vaccination_id>/remind/",
        vaccination_reminder,
        name="vaccination_reminder",
    ),
]