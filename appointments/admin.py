from django.contrib import admin
from .models import Appointment


from django.contrib import admin
from .models import DoctorAvailability

admin.site.register(DoctorAvailability)

admin.site.register(Appointment)