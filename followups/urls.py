from django.urls import path
from .views import (
    followup_list,
    followup_update_status,
    referral_list,
    referral_update_status,
)
<<<<<<< HEAD

urlpatterns = [
    path("", followup_list, name="followup_list"),
    path(
        "<int:task_id>/status/",
        followup_update_status,
        name="followup_update_status",
    ),
    path("referrals/", referral_list, name="referral_list"),
    path(
        "referrals/<int:referral_id>/status/",
        referral_update_status,
        name="referral_update_status",
    ),
]
=======
urlpatterns = [
    path('', followup_list, name='followup_list'),
    path('<int:task_id>/status/', followup_update_status, name='followup_update_status'),
    path('referrals/', referral_list, name='referral_list'),
    path('referrals/<int:referral_id>/status/', referral_update_status, name='referral_update_status'),
]
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
