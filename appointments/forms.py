from django import forms
from .models import Appointment
class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ('facility','appointment_date','purpose','patient_note')
        widgets = {'appointment_date': forms.DateTimeInput(attrs={'type':'datetime-local'})}
