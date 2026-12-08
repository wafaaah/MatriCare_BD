from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from patients.models import PatientProfile
from .models import PregnancyProfile
from .forms import PregnancyProfileForm
from .utils import calculate_gestational_age

@login_required
def pregnancy_list(request):
    if request.user.role != 'patient':
        messages.error(request, 'This page is for patient accounts.')
        return redirect('dashboard')
    profile = get_object_or_404(PatientProfile, user=request.user)
    pregnancies = profile.pregnancies.all().order_by('-created_at')
    return render(request, 'pregnancies/list.html', {'pregnancies': pregnancies})

@login_required
def pregnancy_add(request):
    if request.user.role != 'patient':
        messages.error(request, 'This page is for patient accounts.')
        return redirect('dashboard')
    patient = get_object_or_404(PatientProfile, user=request.user)
    if request.method == 'POST':
        form = PregnancyProfileForm(request.POST)
        if form.is_valid():
            pregnancy = form.save(commit=False)
            pregnancy.patient = patient
            pregnancy.save()
            messages.success(request, 'Pregnancy information saved. The LMP-based date is an estimate.')
            return redirect('pregnancy_list')
    else:
        form = PregnancyProfileForm()
    return render(request, 'shared/model_form.html', {'form': form, 'page_title': 'Add pregnancy information'})
