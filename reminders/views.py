from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import Reminder

@login_required
def reminder_list(request):
    return render(request, 'reminders/list.html', {'reminders': Reminder.objects.filter(recipient=request.user).order_by('scheduled_at')})
