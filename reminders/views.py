# reminders/views.py

from datetime import datetime

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from health_records.models import MedicationRecord
from .models import Reminder


@login_required
def reminder_list(request):
    reminders = Reminder.objects.filter(
        recipient=request.user
    ).order_by("is_read", "scheduled_at")

    return render(request, "reminders/list.html", {
        "reminders": reminders,
    })


@login_required
def reminder_mark_read(request, reminder_id):
    if request.method != "POST":
        return redirect("reminder_list")

    reminder = get_object_or_404(
        Reminder,
        pk=reminder_id,
        recipient=request.user,
    )
    reminder.is_read = True
    reminder.save(update_fields=["is_read"])

    messages.success(request, "Reminder marked as read.")
    return redirect("reminder_list")


@login_required
def medication_reminder_add(request, medication_id):
    if request.method != "POST" or request.user.role != "patient":
        return redirect("care_plan")

    medication = get_object_or_404(
        MedicationRecord,
        pk=medication_id,
        pregnancy__patient__user=request.user,
    )

    try:
        scheduled_at = datetime.strptime(
            request.POST.get("scheduled_at", ""),
            "%Y-%m-%dT%H:%M",
        )
        scheduled_at = timezone.make_aware(
            scheduled_at,
            timezone.get_current_timezone(),
        )
    except (TypeError, ValueError):
        messages.error(request, "Choose a valid reminder date and time.")
        return redirect("care_plan")

    if scheduled_at <= timezone.now():
        messages.error(request, "Choose a future reminder date and time.")
        return redirect("care_plan")

    Reminder.objects.create(
        recipient=request.user,
        reminder_type="medication",
        message=f"Medication reminder: {medication.name}",
        scheduled_at=scheduled_at,
    )

    messages.success(request, "Medication reminder added.")
    return redirect("reminder_list")