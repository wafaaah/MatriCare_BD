from django.urls import path
from . import views
urlpatterns = [
    path('', views.appointment_list, name='appointment_list'),
    path('request/<int:pregnancy_id>/', views.appointment_add, name='appointment_add'),
    path('<int:appointment_id>/status/', views.appointment_update_status, name='appointment_update_status'),
]
