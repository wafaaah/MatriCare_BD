from django.urls import path
from .views import postnatal_list, postnatal_checkin_status

urlpatterns = [
<<<<<<< HEAD
    path("", postnatal_list, name="postnatal_list"),
    path(
        "checkins/<int:checkin_id>/status/",
        postnatal_checkin_status,
        name="postnatal_checkin_status",
    ),
]
=======
    path('', postnatal_list, name='postnatal_list'),
    path('checkins/<int:checkin_id>/status/', postnatal_checkin_status, name='postnatal_checkin_status'),
]
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
