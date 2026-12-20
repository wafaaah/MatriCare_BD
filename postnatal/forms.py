from django import forms
from .models import PostnatalCheckIn


class PostnatalCheckInForm(forms.ModelForm):
    class Meta:
        model = PostnatalCheckIn
        fields = ("person", "scheduled_date", "notes")
        widgets = {
            "scheduled_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
