from django.db import models
from patients.models import PatientProfile
from accounts.models import User
from .utils import calculate_due_date

class PregnancyProfile(models.Model):
    STATUS_CHOICES = [('ongoing','Ongoing'),('completed','Completed'),('not_active','Not active')]
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='pregnancies')
    last_menstrual_period = models.DateField(null=True, blank=True)
    estimated_due_date = models.DateField(null=True, blank=True)
    clinically_established_due_date = models.DateField(null=True, blank=True)
    due_date_source = models.CharField(max_length=120, blank=True, help_text='For example: provider assessment or ultrasound report')
    pregnancy_number = models.PositiveSmallIntegerField(default=1)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ongoing')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.last_menstrual_period and not self.clinically_established_due_date:
            self.estimated_due_date = calculate_due_date(self.last_menstrual_period)
        super().save(*args, **kwargs)

    def __str__(self):
        return f'Pregnancy #{self.pregnancy_number} - {self.patient}'
