from django import forms
from .models import PostnatalCheckIn


class PostnatalCheckInForm(forms.ModelForm):
    class Meta:
        model = PostnatalCheckIn
<<<<<<< HEAD
        fields = ("person", "scheduled_date", "notes")
        widgets = {
            "scheduled_date": forms.DateInput(attrs={"type": "date"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
=======
        fields = ('person', 'scheduled_date', 'notes')
        widgets = {
            'scheduled_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
