from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from patients.models import PatientProfile
from .models import PregnancyProfile
from .forms import PregnancyProfileForm
from .utils import calculate_gestational_age

from django.utils import timezone

# pregnancies/views.py
from django.utils import timezone

@login_required
def pregnancy_list(request):
    if request.user.role != "patient":
        messages.error(request, "This page is for patient accounts.")
        return redirect("dashboard")

    profile = get_object_or_404(PatientProfile, user=request.user)
    pregnancies = profile.pregnancies.all().order_by("-created_at")
    today = timezone.localdate()

    for pregnancy in pregnancies:
        due_date = (
            pregnancy.clinically_established_due_date
            or pregnancy.estimated_due_date
        )

        pregnancy.progress = None

        if due_date:
            days_pregnant = max(0, min(280, 280 - (due_date - today).days))
            pregnancy.progress = {
                "weeks": days_pregnant // 7,
                "days": days_pregnant % 7,
                "percent": round(days_pregnant / 280 * 100),
                "trimester": (
                    1 if days_pregnant < 98
                    else 2 if days_pregnant < 196
                    else 3
                ),
            }

    return render(
        request,
        "pregnancies/list.html",
        {"pregnancies": pregnancies},
    )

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


# 3. Pregnancy progress visualization
# Add this helper to pregnancies/views.py and pass its result to your template.




def pregnancy_progress(pregnancy):
    due_date = (
        pregnancy.clinically_established_due_date
        or pregnancy.estimated_due_date
    )

    if not due_date:
        return None

    today = timezone.localdate()
    days_pregnant = max(0, 280 - (due_date - today).days)
    days_pregnant = min(days_pregnant, 280)

    return {
        "weeks": days_pregnant // 7,
        "days": days_pregnant % 7,
        "percent": round(days_pregnant / 280 * 100),
        "trimester": (
            1 if days_pregnant < 98
            else 2 if days_pregnant < 196
            else 3
        ),
    }