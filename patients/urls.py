from django.urls import path
from . import views
<<<<<<< HEAD

urlpatterns = [
    path("profile/", views.profile_edit, name="patient_profile"),
    path("emergency-card/", views.emergency_card, name="emergency_card"),
]
=======
urlpatterns = [
    path('profile/', views.profile_edit, name='patient_profile'),
    path('emergency-card/', views.emergency_card, name='emergency_card'),
]
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
