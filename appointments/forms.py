from django import forms
from django.utils import timezone

from accounts.models import User
from facilities.models import Facility
from .availability import slot_is_available
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = (
            "facility",
            "doctor",
            "appointment_date",
            "purpose",
            "patient_note",
        )
        widgets = {
            "appointment_date": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            ),
            "patient_note": forms.Textarea(attrs={"rows": 3}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["facility"].queryset = Facility.objects.filter(
            is_active=True
        ).order_by("district", "name")
        self.fields["doctor"].queryset = User.objects.filter(
            role="doctor",
            is_active=True,
        ).order_by("last_name", "first_name", "username")

    def clean(self):
        cleaned_data = super().clean()
        appointment_date = cleaned_data.get("appointment_date")
        doctor = cleaned_data.get("doctor")
        facility = cleaned_data.get("facility")

        if appointment_date and appointment_date <= timezone.now():
            self.add_error(
                "appointment_date",
                "Choose a future appointment date and time.",
            )
        elif appointment_date and doctor and facility:
            if not slot_is_available(doctor, facility, appointment_date):
                self.add_error(
                    "appointment_date",
                    "That doctor is not available at this facility and time.",
                )

        return cleaned_data