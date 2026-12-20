from django.urls import path
from .views import facility_list
urlpatterns = [path('', facility_list, name='facility_list')]
