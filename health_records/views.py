# health_records/views.py

from datetime import datetime, time

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from reminders.models import Reminder
from .models import HealthRecord, MedicationRecord, VaccinationRecord


@login_required
def record_list(request):
    user = request.user

    if user.role == "patient":
        records = HealthRecord.objects.filter(
            pregnancy__patient__user=user
        )
    elif user.role == "doctor":
        records = HealthRecord.objects.filter(
            pregnancy__appointments__doctor=user
        ).distinct()
    elif user.is_staff or user.role == "admin":
        records = HealthRecord.objects.all()
    else:
        records = HealthRecord.objects.none()

    return render(request, "health_records/list.html", {
        "records": records.select_related("pregnancy"),
    })


@login_required
def care_plan(request):
    user = request.user

    if user.role == "patient":
        pregnancy_filter = {"pregnancy__patient__user": user}
    elif user.role == "doctor":
        pregnancy_filter = {"pregnancy__appointments__doctor": user}
    elif user.is_staff or user.role == "admin":
        pregnancy_filter = {}
    else:
        pregnancy_filter = None

    if pregnancy_filter is None:
        medications = MedicationRecord.objects.none()
        vaccinations = VaccinationRecord.objects.none()
    else:
        medications = MedicationRecord.objects.filter(**pregnancy_filter)
        vaccinations = VaccinationRecord.objects.filter(**pregnancy_filter)

        if user.role == "doctor":
            medications = medications.distinct()
            vaccinations = vaccinations.distinct()

    return render(request, "health_records/care_plan.html", {
        "medications": medications.select_related("pregnancy"),
        "vaccinations": vaccinations.select_related("pregnancy"),
    })


@login_required
def vaccination_reminder(request, vaccination_id):
    if request.method != "POST" or request.user.role != "patient":
        return redirect("care_plan")

    vaccination = get_object_or_404(
        VaccinationRecord,
        pk=vaccination_id,
        pregnancy__patient__user=request.user,
    )

    if not vaccination.due_date or vaccination.completion_date:
        messages.error(request, "A reminder is not available for this vaccination.")
        return redirect("care_plan")

    scheduled_at = timezone.make_aware(
        datetime.combine(vaccination.due_date, time.min),
        timezone.get_current_timezone(),
    )
    message = f"Vaccination due: {vaccination.vaccine_name}"

    _, created = Reminder.objects.get_or_create(
        recipient=request.user,
        reminder_type="vaccination",
        message=message,
        scheduled_at=scheduled_at,
    )

    if created:
        messages.success(request, "Vaccination reminder added.")
    else:
        messages.info(request, "A reminder for this vaccination already exists.")

    return redirect("care_plan")