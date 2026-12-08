from django.urls import path
from .views import postnatal_list

urlpatterns = [path('', postnatal_list, name='postnatal_list')]
