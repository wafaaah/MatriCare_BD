from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import ReferralForm
from .models import FollowUpTask, Referral


@login_required
def followup_list(request):
    user = request.user

    if user.role == "patient":
        tasks = FollowUpTask.objects.filter(patient__user=user)
    elif user.role == "health_worker":
        tasks = FollowUpTask.objects.filter(assigned_worker=user)
    elif user.is_staff or user.role == "admin":
        tasks = FollowUpTask.objects.all()
    else:
        tasks = FollowUpTask.objects.none()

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


@login_required
def followup_update_status(request, task_id):
    if request.method != "POST":
        return redirect("followup_list")

    task = get_object_or_404(FollowUpTask, pk=task_id)
    user = request.user

    can_update = user.is_staff or user.role == "admin" or (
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


@login_required
def referral_list(request):
    user = request.user

    if user.role == "patient":
        referrals = Referral.objects.filter(patient__user=user)
    elif user.role in {"health_worker", "doctor"}:
        referrals = Referral.objects.filter(referred_by=user)
    elif user.is_staff or user.role == "admin":
        referrals = Referral.objects.all()
    else:
        referrals = Referral.objects.none()

    can_create = (
        user.role in {"health_worker", "doctor", "admin"}
        or user.is_staff
    )
    form = ReferralForm(request.POST or None) if can_create else None

    if can_create and request.method == "POST" and form.is_valid():
        referral = form.save(commit=False)
        referral.referred_by = user
        referral.save()
        messages.success(request, "Referral created.")
        return redirect("referral_list")

    referrals = referrals.select_related(
        "patient",
        "patient__user",
        "facility",
        "referred_by",
    ).order_by("-created_at")

    return render(
        request,
        "followups/referrals.html",
        {
            "referrals": referrals,
            "form": form,
        },
    )


@login_required
def referral_update_status(request, referral_id):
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
    elif new_status not in {"pending", "accepted", "completed", "cancelled"}:
        messages.error(request, "Choose a valid referral status.")
    elif referral.status in {"completed", "cancelled"}:
        messages.error(
            request,
            "Completed or cancelled referrals cannot be changed.",
        )
    else:
        referral.status = new_status
        referral.save(update_fields=["status"])
        messages.success(request, "Referral status updated.")

    return redirect("referral_list")