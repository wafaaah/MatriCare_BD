from django import forms
from django.utils import timezone

from .models import Reminder


class ReminderForm(forms.ModelForm):
    class Meta:
        model = Reminder
        fields = ("reminder_type", "message", "scheduled_at")
        widgets = {
            "scheduled_at": forms.DateTimeInput(
                attrs={"type": "datetime-local"}
            ),
        }

    def clean_scheduled_at(self):
        scheduled_at = self.cleaned_data["scheduled_at"]

        if scheduled_at <= timezone.now():
            raise forms.ValidationError("Choose a future reminder date and time.")

        return scheduled_at