from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from .models import Appointment
from .forms import AppointmentForm

@login_required
def appointment_list(request):
    user = request.user
    if user.role == 'patient':
        qs = Appointment.objects.filter(pregnancy__patient__user=user)
    elif user.role == 'doctor':
        qs = Appointment.objects.filter(doctor=user)
    elif user.is_staff or user.role == 'admin':
        qs = Appointment.objects.all()
    else:
        qs = Appointment.objects.none()
    return render(request, 'appointments/list.html', {'appointments': qs.select_related('pregnancy','facility').order_by('-appointment_date')})

@login_required
def appointment_add(request, pregnancy_id):
    if request.user.role != 'patient':
        messages.error(request, 'Only patients can request their appointments.')
        return redirect('dashboard')
    patient = get_object_or_404(PatientProfile, user=request.user)
    pregnancy = get_object_or_404(PregnancyProfile, pk=pregnancy_id, patient=patient)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.pregnancy = pregnancy
            obj.save()
            messages.success(request, 'Appointment request submitted.')
            return redirect('appointment_list')
    else:
        form = AppointmentForm()
    return render(request, 'shared/model_form.html', {'form': form, 'page_title': 'Request ANC appointment'})
