from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import PatientRegistrationForm
from patients.models import PatientProfile

def register(request):
    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            PatientProfile.objects.get_or_create(user=user)
            login(request, user)
            messages.success(request, 'Your account was created.')
            return redirect('dashboard')
    else:
        form = PatientRegistrationForm()
    return render(request, 'accounts/register.html', {'form': form})
