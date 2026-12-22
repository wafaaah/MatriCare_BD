from django import forms
from django.utils import timezone

from accounts.models import User
from facilities.models import Facility
from pregnancies.models import PregnancyProfile

from .availability import slot_is_available
from .models import Appointment


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = (
            "pregnancy",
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

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["pregnancy"].queryset = PregnancyProfile.objects.none()
        self.fields["facility"].queryset = Facility.objects.filter(
            is_active=True
        ).order_by("district", "name")
        self.fields["doctor"].queryset = User.objects.filter(
            role="doctor",
            is_active=True,
        ).order_by("last_name", "first_name", "username")

        # Restrict the pregnancy dropdown to this patient's ongoing pregnancies.
        if user and user.is_authenticated:
            self.fields["pregnancy"].queryset = PregnancyProfile.objects.filter(
                patient__user=user,
                status="ongoing",
            ).order_by("pregnancy_number")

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


class AppointmentRescheduleForm(forms.Form):
    appointment_date = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )

    def __init__(self, *args, appointment, **kwargs):
        self.appointment = appointment
        super().__init__(*args, **kwargs)

    def clean_appointment_date(self):
        appointment_date = self.cleaned_data["appointment_date"]

        if appointment_date <= timezone.now():
            raise forms.ValidationError(
                "Choose a future appointment date and time."
            )

        if not self.appointment.doctor or not self.appointment.facility:
            raise forms.ValidationError(
                "This appointment needs a doctor and facility before it can be rescheduled."
            )

        if not slot_is_available(
            self.appointment.doctor,
            self.appointment.facility,
            appointment_date,
            exclude_id=self.appointment.id,
        ):
            raise forms.ValidationError(
                "That doctor is not available at this facility and time."
            )

        return appointment_date