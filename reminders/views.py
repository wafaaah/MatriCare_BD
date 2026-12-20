from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
<<<<<<< HEAD

from .models import Reminder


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
=======
from .models import Reminder

@login_required
def reminder_list(request):
    reminders = Reminder.objects.filter(recipient=request.user).order_by('is_read', 'scheduled_at')
    return render(request, 'reminders/list.html', {'reminders': reminders})
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32


@login_required
def reminder_mark_read(request, reminder_id):
<<<<<<< HEAD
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
=======
    if request.method != 'POST':
        return redirect('reminder_list')

    reminder = get_object_or_404(Reminder, pk=reminder_id, recipient=request.user)
    reminder.is_read = True
    reminder.save(update_fields=['is_read'])
    messages.success(request, 'Reminder marked as read.')
    return redirect('reminder_list')
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
