from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404

from .forms import PostnatalCheckInForm
from .models import PostnatalCheckIn, PostnatalRecord


@login_required
def postnatal_list(request):
    user = request.user

    if user.role == "patient":
        records = PostnatalRecord.objects.filter(
            pregnancy__patient__user=user
        )
    elif user.role == "doctor":
        records = PostnatalRecord.objects.filter(
            pregnancy__appointments__doctor=user
        ).distinct()
    elif user.role == "health_worker":
        records = PostnatalRecord.objects.filter(
            pregnancy__patient__followup_tasks__assigned_worker=user
        ).distinct()
    elif user.is_staff or user.role == "admin":
        records = PostnatalRecord.objects.all()
    else:
        records = PostnatalRecord.objects.none()

    can_manage = (
        user.is_staff
        or user.role in {"admin", "doctor", "health_worker"}
    )
    form = PostnatalCheckInForm(request.POST or None) if can_manage else None

    if request.method == "POST" and can_manage and form.is_valid():
        record_id = request.POST.get("record_id")
        record = get_object_or_404(records, pk=record_id)
        checkin = form.save(commit=False)
        checkin.record = record
        checkin.save()
        messages.success(request, "Postnatal check-in added.")
        return redirect("postnatal_list")

    records = records.prefetch_related("checkins").select_related(
        "pregnancy",
        "pregnancy__patient",
        "pregnancy__patient__user",
    )

    return render(
        request,
        "postnatal/list.html",
        {"records": records, "form": form},
    )


@login_required
def postnatal_checkin_status(request, checkin_id):
    if request.method != "POST":
        return redirect("postnatal_list")

    checkin = get_object_or_404(PostnatalCheckIn, pk=checkin_id)
    user = request.user

    if user.is_staff or user.role == "admin":
        allowed = True
    elif user.role == "doctor":
        allowed = checkin.record.pregnancy.appointments.filter(
            doctor=user
        ).exists()
    elif user.role == "health_worker":
        allowed = checkin.record.pregnancy.patient.followup_tasks.filter(
            assigned_worker=user
        ).exists()
    else:
        allowed = False

    new_status = request.POST.get("status")

    if not allowed or new_status not in {"planned", "completed", "missed"}:
        messages.error(request, "You cannot update this check-in.")
    else:
        checkin.status = new_status
        checkin.save(update_fields=["status"])
        messages.success(request, "Postnatal check-in updated.")

    return redirect("postnatal_list")
