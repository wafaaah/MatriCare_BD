from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import FollowUpTask

@login_required
def followup_list(request):
    if request.user.role == 'patient':
        tasks = FollowUpTask.objects.filter(patient__user=request.user)
    elif request.user.role == 'health_worker':
        tasks = FollowUpTask.objects.filter(assigned_worker=request.user)
    elif request.user.is_staff:
        tasks = FollowUpTask.objects.all()
    else:
        tasks = FollowUpTask.objects.none()
    return render(request, 'followups/list.html', {'tasks': tasks.select_related('patient','assigned_worker')})
