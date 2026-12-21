from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import HealthRecord
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, get_object_or_404
from django.utils import timezone
from datetime import datetime, time

from pregnancies.models import PregnancyProfile
from reminders.models import Reminder
from .models import HealthRecord, MedicationRecord, VaccinationRecord

@login_required
def record_list(request):
    user = request.user
    if user.role == 'patient':
        records = HealthRecord.objects.filter(pregnancy__patient__user=user)
    elif user.role == 'doctor':
        # Doctors can see records only for pregnancies linked to their appointments.
        records = HealthRecord.objects.filter(pregnancy__appointments__doctor=user).distinct()
    elif user.is_staff:
        records = HealthRecord.objects.all()
    else:
        records = HealthRecord.objects.none()
    return render(request, 'health_records/list.html', {'records': records.select_related('pregnancy')})

@login_required
def care_plan(request):
    user = request.user

    if user.role == "patient":
        pregnancies = PregnancyProfile.objects.filter(
            patient__user=user
        )
    elif user.role == "doctor":
        pregnancies = PregnancyProfile.objects.filter(
            appointments__doctor=user
        ).distinct()
    elif user.role == "health_worker":
        pregnancies = PregnancyProfile.objects.filter(
            patient__followup_tasks__assigned_worker=user
        ).distinct()
    elif user.is_staff or user.role == "admin":
        pregnancies = PregnancyProfile.objects.all()
    else:
        pregnancies = PregnancyProfile.objects.none()

    medications = MedicationRecord.objects.filter(
        pregnancy__in=pregnancies
    ).select_related("pregnancy")
    vaccinations = VaccinationRecord.objects.filter(
        pregnancy__in=pregnancies
    ).select_related("pregnancy")

    return render(
        request,
        "health_records/care_plan.html",
        {
            "medications": medications,
            "vaccinations": vaccinations,
        },
    )


@login_required
def vaccination_reminder(request, vaccination_id):
    if request.method != "POST" or request.user.role != "patient":
        return redirect("care_plan")

    vaccination = get_object_or_404(
        VaccinationRecord,
        pk=vaccination_id,
        pregnancy__patient__user=request.user,
    )

    if vaccination.due_date is None:
        messages.error(request, "This vaccination has no due date recorded.")
        return redirect("care_plan")

    reminder_message = f"{vaccination.vaccine_name} is due."
    already_added = Reminder.objects.filter(
        recipient=request.user,
        reminder_type="vaccination",
        message=reminder_message,
    ).exists()

    if not already_added:
        local_due_time = datetime.combine(
            vaccination.due_date,
            time(hour=9),
        )
        scheduled_at = timezone.make_aware(
            local_due_time,
            timezone.get_current_timezone(),
        )

        Reminder.objects.create(
            recipient=request.user,
            reminder_type="vaccination",
            message=reminder_message,
            scheduled_at=scheduled_at,
        )

    messages.success(request, "Vaccination reminder saved.")
    return redirect("care_plan")