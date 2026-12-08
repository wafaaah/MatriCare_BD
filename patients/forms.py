from django import forms
from .models import PatientProfile

class PatientProfileForm(forms.ModelForm):
    class Meta:
        model = PatientProfile
        exclude = ('user', 'created_at')
        widgets = {'date_of_birth': forms.DateInput(attrs={'type': 'date'})}
