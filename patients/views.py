from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from facilities.models import Facility
from .forms import PatientProfileForm
from .models import PatientProfile


@login_required
def profile_edit(request):
    if request.user.role != "patient":
        messages.error(
            request,
            "Only patient accounts can edit a patient profile.",
        )
        return redirect("dashboard")

    profile, _ = PatientProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        form = PatientProfileForm(request.POST, instance=profile)

        if form.is_valid():
            item = form.save(commit=False)
            item.user = request.user
            item.save()
            messages.success(request, "Profile saved.")
            return redirect("dashboard")
    else:
        form = PatientProfileForm(instance=profile)

    return render(
        request,
        "shared/model_form.html",
        {"form": form, "page_title": "My patient profile"},
    )


@login_required
def emergency_card(request):
    if request.user.role != "patient":
        messages.error(
            request,
            "The emergency card is available for patient accounts.",
        )
        return redirect("dashboard")

    profile, _ = PatientProfile.objects.get_or_create(user=request.user)
    pregnancies = profile.pregnancies.filter(
        status="ongoing"
    ).order_by("-created_at")

    facilities = Facility.objects.filter(is_active=True)
    if profile.district:
        facilities = facilities.filter(
            district__icontains=profile.district
        )
    facilities = facilities.order_by("name")[:5]

    return render(
        request,
        "patients/emergency_card.html",
        {
            "profile": profile,
            "pregnancies": pregnancies,
            "facilities": facilities,
        },
    )
