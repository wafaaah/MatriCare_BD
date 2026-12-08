from django import forms
from .models import PregnancyProfile

class PregnancyProfileForm(forms.ModelForm):
    class Meta:
        model = PregnancyProfile
        fields = ('last_menstrual_period','clinically_established_due_date','due_date_source','pregnancy_number','notes')
        widgets = {
            'last_menstrual_period': forms.DateInput(attrs={'type':'date'}),
            'clinically_established_due_date': forms.DateInput(attrs={'type':'date'}),
        }
