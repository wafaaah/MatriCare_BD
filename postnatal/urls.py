from django.urls import path
from .views import postnatal_list, postnatal_checkin_status

urlpatterns = [
    path("", postnatal_list, name="postnatal_list"),
    path(
        "checkins/<int:checkin_id>/status/",
        postnatal_checkin_status,
        name="postnatal_checkin_status",
    ),
]
