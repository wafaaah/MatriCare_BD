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
    
    RESCHEDULE_STATUS = [
        ("none", "No request"),
        ("pending", "Pending"),
        ("approved", "Approved"),
        ("rejected", "Rejected"),
    ]

    reschedule_requested_for = models.DateTimeField(null=True, blank=True)
    reschedule_status = models.CharField(
        max_length=12,
        choices=RESCHEDULE_STATUS,
        default="none",
    )

class DoctorAvailability(models.Model):
    WEEKDAYS = [
        (0, "Monday"),
        (1, "Tuesday"),
        (2, "Wednesday"),
        (3, "Thursday"),
        (4, "Friday"),
        (5, "Saturday"),
        (6, "Sunday"),
    ]

    doctor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={"role": "doctor"},
        related_name="availability_slots",
    )
    facility = models.ForeignKey(
        "facilities.Facility",
        on_delete=models.CASCADE,
        related_name="doctor_availability",
    )
    weekday = models.PositiveSmallIntegerField(choices=WEEKDAYS)
    start_time = models.TimeField()
    end_time = models.TimeField()
    slot_minutes = models.PositiveSmallIntegerField(default=30)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["weekday", "start_time"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "facility", "weekday", "start_time"],
                name="unique_doctor_availability_start",
            )
        ]

    def __str__(self):
        return (
            f"{self.doctor} · {self.facility} · "
            f"{self.get_weekday_display()} {self.start_time}"
        )

