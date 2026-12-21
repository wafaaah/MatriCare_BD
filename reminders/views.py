from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .models import Reminder
from .forms import ReminderForm

@login_required
def reminder_list(request):
    reminders = Reminder.objects.filter(
        recipient=request.user
    ).order_by("is_read", "scheduled_at")

    return render(
        request,
        "reminders/list.html",
        {"reminders": reminders},
    )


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
def reminder_add(request):
    form = ReminderForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        reminder = form.save(commit=False)
        reminder.recipient = request.user
        reminder.save()
        messages.success(request, "Reminder added.")
        return redirect("reminder_list")

    return render(
        request,
        "shared/model_form.html",
        {"form": form, "page_title": "Add reminder"},
    )