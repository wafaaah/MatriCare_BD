from django.contrib import admin
from .models import HealthRecord, MedicationRecord, VaccinationRecord
admin.site.register(HealthRecord)
admin.site.register(MedicationRecord)
admin.site.register(VaccinationRecord)
