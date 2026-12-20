<<<<<<< HEAD
# appointments/models.py

from django.conf import settings
from django.db import models

from facilities.models import Facility
from pregnancies.models import PregnancyProfile


class Appointment(models.Model):
    STATUS = [
        ("requested", "Requested"),
        ("confirmed", "Confirmed"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
        ("missed", "Missed"),
    ]

    pregnancy = models.ForeignKey(
        PregnancyProfile,
        on_delete=models.CASCADE,
        related_name="appointments",
    )
    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="doctor_appointments",
    )
    facility = models.ForeignKey(
        Facility,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    appointment_date = models.DateTimeField()
    purpose = models.CharField(
        max_length=180,
        default="Antenatal care visit",
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="requested",
    )
    patient_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.pregnancy} - {self.appointment_date:%Y-%m-%d}"
=======
from django.conf import settings
from django.db import models
from pregnancies.models import PregnancyProfile
from facilities.models import Facility

class Appointment(models.Model):
    STATUS = [('requested','Requested'),('confirmed','Confirmed'),('completed','Completed'),('cancelled','Cancelled'),('missed','Missed')]
    pregnancy = models.ForeignKey(PregnancyProfile, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='doctor_appointments')
    facility = models.ForeignKey(Facility, on_delete=models.SET_NULL, null=True, blank=True)
    appointment_date = models.DateTimeField()
    purpose = models.CharField(max_length=180, default='Antenatal care visit')
    status = models.CharField(max_length=20, choices=STATUS, default='requested')
    patient_note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'{self.pregnancy} - {self.appointment_date:%Y-%m-%d}'
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
