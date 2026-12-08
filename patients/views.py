from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import PatientProfile
from .forms import PatientProfileForm

@login_required
def profile_edit(request):
    if request.user.role != 'patient':
        messages.error(request, 'Only patient accounts can edit a patient profile.')
        return redirect('dashboard')
    profile, created = PatientProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=profile)
        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.save()
            messages.success(request, 'Profile saved.')
            return redirect('dashboard')
    else:
        form = PatientProfileForm(instance=profile)
    return render(request, 'shared/model_form.html', {'form': form, 'page_title': 'My patient profile'})
