from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
<<<<<<< HEAD

from .models import FollowUpTask

from .models import FollowUpTask, Referral
from .forms import ReferralForm

from django.utils import timezone

@login_required
def followup_list(request):
    if request.user.role == "patient":
        tasks = FollowUpTask.objects.filter(patient__user=request.user)
    elif request.user.role == "health_worker":
=======
from django.utils import timezone
from .models import FollowUpTask, Referral
from .forms import ReferralForm

@login_required
def followup_list(request):
    if request.user.role == 'patient':
        tasks = FollowUpTask.objects.filter(patient__user=request.user)
    elif request.user.role == 'health_worker':
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
        tasks = FollowUpTask.objects.filter(assigned_worker=request.user)
    elif request.user.is_staff:
        tasks = FollowUpTask.objects.all()
    else:
        tasks = FollowUpTask.objects.none()
<<<<<<< HEAD

    tasks = tasks.select_related("patient", "assigned_worker")
    return render(request, "followups/list.html", {"tasks": tasks})
   

    tasks = tasks.select_related("patient", "assigned_worker")
    today = timezone.localdate()
    active_tasks = tasks.exclude(status__in=["completed", "cancelled"])
    overdue_count = active_tasks.filter(due_date__lt=today).count()
    task_filter = request.GET.get("filter", "all")

    if task_filter == "overdue":
        tasks = tasks.filter(due_date__lt=today).exclude(
            status__in=["completed", "cancelled"]
        )
    elif task_filter == "upcoming":
        tasks = tasks.filter(due_date__gte=today).exclude(
            status__in=["completed", "cancelled"]
        )

    tasks = tasks.order_by("due_date", "created_at")

    return render(
        request,
        "followups/list.html",
        {
            "tasks": tasks,
            "today": today,
            "task_filter": task_filter,
            "overdue_count": overdue_count,
        },
    )
=======
    tasks = tasks.select_related('patient', 'assigned_worker')
    today = timezone.localdate()
    active_tasks = tasks.exclude(status__in=['completed', 'cancelled'])
    overdue_count = active_tasks.filter(due_date__lt=today).count()
    task_filter = request.GET.get('filter', 'all')

    if task_filter == 'overdue':
        tasks = tasks.filter(due_date__lt=today).exclude(
            status__in=['completed', 'cancelled']
        )
    elif task_filter == 'upcoming':
        tasks = tasks.filter(due_date__gte=today).exclude(
            status__in=['completed', 'cancelled']
        )

    tasks = tasks.order_by('due_date', 'created_at')
    return render(request, 'followups/list.html', {
        'tasks': tasks,
        'today': today,
        'task_filter': task_filter,
        'overdue_count': overdue_count,
    })
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32


@login_required
def followup_update_status(request, task_id):
<<<<<<< HEAD
    if request.method != "POST":
        return redirect("followup_list")

    task = get_object_or_404(FollowUpTask, pk=task_id)
    user = request.user

    can_update = user.is_staff or (
        user.role == "health_worker"
        and task.assigned_worker_id == user.id
    )
    new_status = request.POST.get("status")

    if not can_update:
        messages.error(request, "You cannot update this follow-up task.")
    elif new_status not in {"open", "in_progress", "completed"}:
        messages.error(request, "Choose a valid task status.")
    else:
        task.status = new_status
        task.save(update_fields=["status"])
        messages.success(request, "Follow-up task updated.")

    return redirect("followup_list")
=======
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

>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32

@login_required
def referral_list(request):
    user = request.user
<<<<<<< HEAD

    if user.role == "patient":
        referrals = Referral.objects.filter(patient__user=user)
    elif user.role in {"health_worker", "doctor"}:
        referrals = Referral.objects.filter(referred_by=user)
    elif user.is_staff or user.role == "admin":
=======
    if user.role == 'patient':
        referrals = Referral.objects.filter(patient__user=user)
    elif user.role in {'health_worker', 'doctor'}:
        referrals = Referral.objects.filter(referred_by=user)
    elif user.is_staff or user.role == 'admin':
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
        referrals = Referral.objects.all()
    else:
        referrals = Referral.objects.none()

    form = None
<<<<<<< HEAD
    can_create = (
        user.role in {"health_worker", "doctor", "admin"}
        or user.is_staff
    )

    if can_create:
        form = ReferralForm(request.POST or None)

        if request.method == "POST" and form.is_valid():
            referral = form.save(commit=False)
            referral.referred_by = user
            referral.save()
            messages.success(request, "Referral created.")
            return redirect("referral_list")

    referrals = referrals.select_related(
        "patient", "patient__user", "facility", "referred_by"
    ).order_by("-created_at")

    return render(
        request,
        "followups/referrals.html",
        {"referrals": referrals, "form": form},
    )
=======
    if user.role in {'health_worker', 'doctor'} or user.is_staff or user.role == 'admin':
        form = ReferralForm(request.POST or None)
        if request.method == 'POST' and form.is_valid():
            referral = form.save(commit=False)
            referral.referred_by = user
            referral.save()
            messages.success(request, 'Referral created.')
            return redirect('referral_list')

    referrals = referrals.select_related('patient', 'patient__user', 'facility', 'referred_by').order_by('-created_at')
    return render(request, 'followups/referrals.html', {'referrals': referrals, 'form': form})
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32


@login_required
def referral_update_status(request, referral_id):
<<<<<<< HEAD
    if request.method != "POST":
        return redirect("referral_list")

    referral = get_object_or_404(Referral, pk=referral_id)
    user = request.user
    can_update = (
        user.is_staff
        or user.role == "admin"
        or referral.referred_by_id == user.id
    )
    new_status = request.POST.get("status")

    if not can_update:
        messages.error(request, "You cannot update this referral.")
    elif new_status not in {"accepted", "completed", "cancelled"}:
        messages.error(request, "Choose a valid referral status.")
    else:
        referral.status = new_status
        referral.save(update_fields=["status"])
        messages.success(request, "Referral status updated.")

    return redirect("referral_list")
=======
    if request.method != 'POST':
        return redirect('referral_list')

    referral = get_object_or_404(Referral, pk=referral_id)
    user = request.user
    can_update = user.is_staff or user.role == 'admin' or referral.referred_by_id == user.id
    new_status = request.POST.get('status')

    if not can_update:
        messages.error(request, 'You cannot update this referral.')
    elif new_status not in {'pending', 'accepted', 'completed', 'cancelled'}:
        messages.error(request, 'Choose a valid referral status.')
    elif referral.status in {'completed', 'cancelled'}:
        messages.error(request, 'Completed or cancelled referrals cannot be changed.')
    else:
        referral.status = new_status
        referral.save(update_fields=['status'])
        messages.success(request, 'Referral status updated.')

    return redirect('referral_list')
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
