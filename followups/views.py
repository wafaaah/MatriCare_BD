from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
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


@login_required
def followup_update_status(request, task_id):
    if request.method != 'POST':
        return redirect('followup_list')

    task = get_object_or_404(FollowUpTask, pk=task_id)
    user = request.user
    can_update = user.is_staff or (
        user.role == 'health_worker' and task.assigned_worker_id == user.id
    )
    new_status = request.POST.get('status')

    if not can_update:
        messages.error(request, 'You cannot update this follow-up task.')
    elif new_status not in {'open', 'in_progress', 'completed'}:
        messages.error(request, 'Choose a valid task status.')
    else:
        task.status = new_status
        task.save(update_fields=['status'])
        messages.success(request, 'Follow-up task updated.')

    return redirect('followup_list')
