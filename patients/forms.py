# patients/forms.py

from django import forms
from .models import PatientProfile


class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        exclude = ("user", "created_at")
        widgets = {
            "date_of_birth": forms.DateInput(attrs={"type": "date"}),
            "transport_plan": forms.Textarea(attrs={
                "rows": 3,
                "placeholder": (
                    "Transport option, driver or contact, and backup plan"
                ),
            }),
        }
