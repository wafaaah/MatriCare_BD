from django import forms

from facilities.models import Facility
from patients.models import PatientProfile
from .models import Referral


class ReferralForm(forms.ModelForm):
    class Meta:
        model = Referral
        fields = ("patient", "facility", "reason_for_referral")
        widgets = {
            "reason_for_referral": forms.Textarea(attrs={"rows": 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["patient"].queryset = (
            PatientProfile.objects
            .select_related("user")
            .order_by("user__username")
        )
        self.fields["facility"].queryset = (
            Facility.objects
            .filter(is_active=True)
            .order_by("district", "name")
        )
