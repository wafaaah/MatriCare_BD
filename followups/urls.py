from django.urls import path
from .views import followup_list, followup_update_status
urlpatterns = [
    path('', followup_list, name='followup_list'),
    path('<int:task_id>/status/', followup_update_status, name='followup_update_status'),
]
