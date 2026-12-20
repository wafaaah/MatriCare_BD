from django.urls import path
from . import views
urlpatterns = [
    path('', views.pregnancy_list, name='pregnancy_list'),
    path('add/', views.pregnancy_add, name='pregnancy_add'),
]
