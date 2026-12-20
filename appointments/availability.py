from .models import Appointment, DoctorAvailability
from django.utils import timezone


def slot_is_available(doctor, facility, appointment_date, exclude_id=None):
    local_date = timezone.localtime(appointment_date)
    local_time = local_date.time().replace(second=0, microsecond=0)

    schedules = DoctorAvailability.objects.filter(
        doctor=doctor,
        facility=facility,
        weekday=local_date.weekday(),
        is_active=True,
        start_time__lte=local_time,
        end_time__gt=local_time,
    )

    matching_schedule = None

    for schedule in schedules:
        minutes_from_start = (
            local_time.hour * 60 + local_time.minute
            - schedule.start_time.hour * 60
            - schedule.start_time.minute
        )

        if (
            schedule.slot_minutes > 0
            and minutes_from_start % schedule.slot_minutes == 0
        ):
            matching_schedule = schedule
            break

    if matching_schedule is None:
        return False

    conflicts = Appointment.objects.filter(
        doctor=doctor,
        appointment_date=appointment_date,
        status__in=["requested", "confirmed"],
    )

    if exclude_id is not None:
        conflicts = conflicts.exclude(pk=exclude_id)

    return not conflicts.exists()