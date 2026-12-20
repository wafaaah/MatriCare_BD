from django.urls import path
from . import views
<<<<<<< HEAD
urlpatterns = [path('', views.home, name='home'), path('dashboard/', views.dashboard, name='dashboard'), path("reports/", views.service_reports, name="service_reports")]
=======
urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reports/', views.service_reports, name='service_reports'),
]
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
