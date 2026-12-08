from django.conf import settings
from django.db import models
from pregnancies.models import PregnancyProfile

class HealthRecord(models.Model):
    RECORD_TYPES = [('checkup','Checkup'),('measurement','Measurement'),('note','Provider note'),('lab','Lab result')]
    pregnancy = models.ForeignKey(PregnancyProfile, on_delete=models.CASCADE, related_name='health_records')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    record_type = models.CharField(max_length=20, choices=RECORD_TYPES)
    recorded_at = models.DateTimeField()
    summary = models.TextField()
    blood_pressure = models.CharField(max_length=30, blank=True)
    weight_kg = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    attachment = models.FileField(upload_to='medical_reports/', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.get_record_type_display()} - {self.recorded_at:%Y-%m-%d}'

class MedicationRecord(models.Model):
    pregnancy = models.ForeignKey(PregnancyProfile, on_delete=models.CASCADE, related_name='medications')
    name = models.CharField(max_length=160)
    dosage_instructions = models.CharField(max_length=200, blank=True)
    schedule = models.CharField(max_length=160, blank=True)
    prescribed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    note = models.TextField(blank=True)
    def __str__(self):
        return self.name

class VaccinationRecord(models.Model):
    pregnancy = models.ForeignKey(PregnancyProfile, on_delete=models.CASCADE, related_name='vaccinations')
    vaccine_name = models.CharField(max_length=160)
    due_date = models.DateField(null=True, blank=True)
    completion_date = models.DateField(null=True, blank=True)
    note = models.TextField(blank=True)
    def __str__(self):
        return self.vaccine_name
