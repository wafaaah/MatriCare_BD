from django.urls import path
from . import views

urlpatterns = [
    path("profile/", views.profile_edit, name="patient_profile"),
    path("emergency-card/", views.emergency_card, name="emergency_card"),
]
