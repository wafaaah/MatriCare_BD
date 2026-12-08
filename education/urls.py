from django.urls import path
from .views import article_list
urlpatterns = [path('', article_list, name='education_list')]
