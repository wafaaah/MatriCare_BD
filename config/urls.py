from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path("i18n/", include("django.conf.urls.i18n")),
    path('accounts/', include('accounts.urls')),
    path('patients/', include('patients.urls')),
    path('pregnancies/', include('pregnancies.urls')),
    path('appointments/', include('appointments.urls')),
    path('records/', include('health_records.urls')),
    path('followups/', include('followups.urls')),
    path('facilities/', include('facilities.urls')),
    path('reminders/', include('reminders.urls')),
    path('postnatal/', include('postnatal.urls')),
    path('education/', include('education.urls')),
 + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
]   