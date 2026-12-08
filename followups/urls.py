from django.urls import path
from .views import followup_list
urlpatterns = [path('', followup_list, name='followup_list')]
