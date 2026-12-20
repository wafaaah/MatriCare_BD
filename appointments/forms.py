from django import forms
from django.utils import timezone

from accounts.models import User
from facilities.models import Facility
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
        self.fields["facility"].required = False
        self.fields["facility"].empty_label = "Choose a facility (optional)"

        self.fields["doctor"].queryset = User.objects.filter(
            role="doctor",
            is_active=True,
        ).order_by("last_name", "first_name", "username")
        self.fields["doctor"].required = False
        self.fields["doctor"].empty_label = "Choose a doctor (optional)"

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data["appointment_date"]

        if appointment_date <= timezone.now():
            raise forms.ValidationError(
                "Choose a future appointment date and time."
            )

        return appointment_date
