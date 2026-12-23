from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from reminders.models import Reminder

from .availability import slot_is_available
from .forms import AppointmentForm, AppointmentRescheduleForm
from .models import Appointment, DoctorAvailability


@login_required
def appointment_list(request):
    user = request.user

    if user.role == "patient":
        appointments = Appointment.objects.filter(
            pregnancy__patient__user=user
        )
    elif user.role == "doctor":
        appointments = Appointment.objects.filter(doctor=user)
    elif user.is_staff or user.role == "admin":
        appointments = Appointment.objects.all()
    else:
        appointments = Appointment.objects.none()

    appointments = list(
        appointments.select_related(
            "pregnancy",
            "pregnancy__patient",
            "pregnancy__patient__user",
            "facility",
            "doctor",
        ).order_by("-appointment_date")
    )

    now = timezone.now()

    for appointment in appointments:
        appointment.can_mark_missed = (
            appointment.status == "confirmed"
            and appointment.appointment_date <= now
            and (
                user.is_staff
                or user.role == "admin"
                or (
                    user.role == "doctor"
                    and appointment.doctor_id == user.id
                )
            )
        )

    return render(
        request,
        "appointments/list.html",
        {"appointments": appointments},
    )


@login_required
def appointment_add(request, pregnancy_id):
    if request.user.role != "patient":
        messages.error(request, "Only patients can request appointments.")
        return redirect("dashboard")

    patient = get_object_or_404(
        PatientProfile,
        user=request.user,
    )
    pregnancy = get_object_or_404(
        PregnancyProfile,
        pk=pregnancy_id,
        patient=patient,
    )

    if request.method == "POST":
        form = AppointmentForm(
            request.POST,
            user=request.user,
            initial={"pregnancy": pregnancy},
        )

        if form.is_valid():
            appointment = form.save()

            Reminder.objects.create(
                recipient=request.user,
                reminder_type="appointment",
                message=(
                    f"Your appointment request for "
                    f"{appointment.appointment_date:%b %d, %Y at %I:%M %p} "
                    "was submitted."
                ),
                scheduled_at=timezone.now(),
            )

            messages.success(request, "Appointment request submitted.")
            return redirect("appointment_list")
    else:
        form = AppointmentForm(
            user=request.user,
            initial={"pregnancy": pregnancy},
        )

    availability_slots = (
        DoctorAvailability.objects
        .filter(is_active=True)
        .select_related("doctor", "facility")
        .order_by("weekday", "start_time")
    )

    return render(
        request,
        "appointments/request.html",
        {
            "form": form,
            "availability_slots": availability_slots,
        },
    )

@login_required
def appointment_update_status(request, appointment_id):
    if request.method != "POST":
        return redirect("appointment_list")

    appointment = get_object_or_404(Appointment, pk=appointment_id)
    user = request.user
    new_status = request.POST.get("status")

    if new_status not in {"confirmed", "completed", "cancelled", "missed"}:
        messages.error(request, "Choose a valid appointment status.")
        return redirect("appointment_list")

    is_patient_owner = (
        user.role == "patient"
        and appointment.pregnancy.patient.user_id == user.id
    )
    is_staff_member = user.is_staff or user.role == "admin"
    is_assigned_doctor = (
        user.role == "doctor"
        and appointment.doctor_id == user.id
    )

    if (
        is_patient_owner
        and new_status == "cancelled"
        and appointment.status == "requested"
    ):
        appointment.status = "cancelled"
    elif (
        (is_staff_member or is_assigned_doctor)
        and appointment.status == "requested"
        and new_status in {"confirmed", "cancelled"}
    ):
        appointment.status = new_status
    elif (
        (is_staff_member or is_assigned_doctor)
        and appointment.status == "confirmed"
        and new_status in {"completed", "missed"}
        and appointment.appointment_date <= timezone.now()
    ):
        appointment.status = new_status
    else:
        messages.error(
            request,
            "You cannot change this appointment status.",
        )
        return redirect("appointment_list")

    appointment.save(update_fields=["status"])

    Reminder.objects.create(
        recipient=appointment.pregnancy.patient.user,
        reminder_type="appointment",
        message=(
            f"Your appointment on "
            f"{appointment.appointment_date:%b %d, %Y at %I:%M %p} "
            f"is now {appointment.get_status_display().lower()}."
        ),
        scheduled_at=timezone.now(),
    )

    messages.success(request, "Appointment status updated.")
    return redirect("appointment_list")


@login_required
def appointment_reschedule_request(request, appointment_id):
    if request.user.role != "patient":
        messages.error(
            request,
            "Only patients can request a new appointment time.",
        )
        return redirect("appointment_list")

    appointment = get_object_or_404(
        Appointment,
        pk=appointment_id,
        pregnancy__patient__user=request.user,
        status="confirmed",
    )

    form = AppointmentRescheduleForm(
        request.POST or None,
        appointment=appointment,
    )

    if request.method == "POST" and form.is_valid():
        appointment.reschedule_requested_for = form.cleaned_data[
            "appointment_date"
        ]
        appointment.reschedule_status = "pending"
        appointment.save(
            update_fields=[
                "reschedule_requested_for",
                "reschedule_status",
            ]
        )

        messages.success(request, "Rescheduling request submitted.")
        return redirect("appointment_list")

        pregnancies = PregnancyProfile.objects.none()

    if user.role == "patient":
        pregnancies = PregnancyProfile.objects.filter(
            patient__user=user,
            status="ongoing",
        ).order_by("pregnancy_number")

    return render(
        request,
        "appointments/list.html",
        {
            "appointments": appointments,
            "pregnancies": pregnancies,
        },
    )

@login_required
def appointment_reschedule_decision(request, appointment_id):
    if request.method != "POST":
        return redirect("appointment_list")

    appointment = get_object_or_404(
        Appointment,
        pk=appointment_id,
        reschedule_status="pending",
    )
    user = request.user

    can_manage = (
        user.is_staff
        or user.role == "admin"
        or (
            user.role == "doctor"
            and appointment.doctor_id == user.id
        )
    )

    if not can_manage:
        messages.error(request, "You cannot update this request.")
        return redirect("appointment_list")

    decision = request.POST.get("decision")

    if decision == "approved":
        if not slot_is_available(
            appointment.doctor,
            appointment.facility,
            appointment.reschedule_requested_for,
            exclude_id=appointment.id,
        ):
            messages.error(
                request,
                "That slot is no longer available. Ask the patient to choose another time.",
            )
            return redirect("appointment_list")

        appointment.appointment_date = appointment.reschedule_requested_for
        appointment.reschedule_status = "approved"
        appointment.save(
            update_fields=[
                "appointment_date",
                "reschedule_status",
            ]
        )
    elif decision == "rejected":
        appointment.reschedule_status = "rejected"
        appointment.save(update_fields=["reschedule_status"])
    else:
        messages.error(request, "Choose approve or reject.")
        return redirect("appointment_list")

    Reminder.objects.create(
        recipient=appointment.pregnancy.patient.user,
        reminder_type="appointment",
        message=f"Your rescheduling request was {decision}.",
        scheduled_at=timezone.now(),
    )

    messages.success(request, "Rescheduling request updated.")
    return redirect("appointment_list")