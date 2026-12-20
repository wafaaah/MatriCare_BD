from django.conf import settings
from django.db import models

class PatientProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='patient_profile')
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(blank=True)
    district = models.CharField(max_length=100, blank=True)
    emergency_contact = models.CharField(max_length=30, blank=True)
<<<<<<< HEAD
    consent_to_care_coordination = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    planned_birth_facility = models.CharField(max_length=180, blank=True)
    transport_plan = models.TextField(blank=True)
    birth_companion = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username

=======
    planned_birth_facility = models.CharField(max_length=180, blank=True)
    transport_plan = models.TextField(blank=True)
    birth_companion = models.CharField(max_length=120, blank=True)
    consent_to_care_coordination = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
