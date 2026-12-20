
from django.contrib.auth.decorators import login_required
from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.db.models import Count
from django.utils import timezone

from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from appointments.models import Appointment
from reminders.models import Reminder
from followups.models import FollowUpTask, Referral
from facilities.models import Facility
from health_records.models import (
    HealthRecord,
    MedicationRecord,
    VaccinationRecord
)
from postnatal.models import PostnatalRecord
from education.models import EducationalArticle


User = get_user_model()


def home(request):
    return render(request, 'core/home.html')


<<<<<<< HEAD
=======
@login_required
def service_reports(request):
    if not (request.user.is_staff or request.user.role == 'admin'):
        from django.contrib import messages
        from django.shortcuts import redirect
        messages.error(request, 'Reports are available to authorized staff only.')
        return redirect('dashboard')

    today = timezone.localdate()
    district_rows = list(
        PatientProfile.objects.values('district')
        .exclude(district='')
        .annotate(patient_count=Count('id'))
        .order_by('-patient_count', 'district')
    )
    report = {
        'patients': PatientProfile.objects.count(),
        'ongoing_pregnancies': PregnancyProfile.objects.filter(status='ongoing').count(),
        'overdue_followups': FollowUpTask.objects.exclude(
            status__in=['completed', 'cancelled']
        ).filter(due_date__lt=today).count(),
        'missed_appointments': Appointment.objects.filter(status='missed').count(),
        'pending_referrals': Referral.objects.filter(status='pending').count(),
        'district_rows': district_rows,
    }
    return render(request, 'core/reports.html', {'report': report})


>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
def get_status_summary(queryset):
    """Return a list of status counts for the dashboard chart."""
    return list(
        queryset.values('status')
        .annotate(total=Count('id'))
        .order_by('status')
    )


def make_stat(label, value, icon, color='purple'):
    """Create one dashboard statistic card."""
    return {
        'label': label,
        'value': value,
        'icon': icon,
        'color': color,
    }


def add_appointment_activities(activities, appointments):
    """Add appointment records to recent activity."""
    records = appointments.values(
        'purpose',
        'appointment_date',
        'status',
    )

    for record in records:
        activities.append({
            'category': 'appointment',
            'item': 'Appointment',
            'details': record['purpose'] or 'Antenatal care appointment',
            'date': record['appointment_date'],
            'status': record['status'].replace('_', ' ').title(),
        })


def add_followup_activities(activities, tasks):
    """Add follow-up task records to recent activity."""
    records = tasks.values(
        'task_title',
        'due_date',
        'status',
    )

    for record in records:
        activities.append({
            'category': 'task',
            'item': 'Follow-up',
            'details': record['task_title'],
            'date': record['due_date'],
            'status': record['status'].replace('_', ' ').title(),
        })


def add_reminder_activities(activities, reminders):
    """Add reminder records to recent activity."""
    records = reminders.values(
        'message',
        'scheduled_at',
        'is_read',
    )

    for record in records:
        activities.append({
            'category': 'reminder',
            'item': 'Reminder',
            'details': record['message'],
            'date': record['scheduled_at'],
            'status': 'Read' if record['is_read'] else 'Unread',
        })


@login_required
def dashboard(request):

    user = request.user

    is_admin = user.role == 'admin' or user.is_superuser

    context = {
        'user': user,
        'role': user.role,
        'today': timezone.localdate(),
        'activities': [],
        'stats': [],
        'chart_data': [],
        'overview_title': 'Workspace overview',
    }

    activities = []

    # ========================================
    # ADMINISTRATOR DASHBOARD
    # ========================================

    if is_admin:

        context['overview_title'] = 'System overview'

        context['stats'] = [
            make_stat(
                'Total patients',
                PatientProfile.objects.count(),
                'users'
            ),
            make_stat(
                'Pregnancy profiles',
                PregnancyProfile.objects.count(),
                'baby'
            ),
            make_stat(
                'Doctors',
                User.objects.filter(role='doctor').count(),
                'stethoscope'
            ),
            make_stat(
                'Health workers',
                User.objects.filter(role='health_worker').count(),
                'users'
            ),
            make_stat(
                'Appointments',
                Appointment.objects.count(),
                'calendar'
            ),
            make_stat(
                'Healthcare facilities',
                Facility.objects.count(),
                'building'
            ),
            make_stat(
                'Health records',
                HealthRecord.objects.count(),
                'file'
            ),
            make_stat(
                'Follow-up tasks',
                FollowUpTask.objects.count(),
                'clipboard'
            ),
            make_stat(
                'Referrals',
                Referral.objects.count(),
                'arrow'
            ),
            make_stat(
                'Reminders',
                Reminder.objects.count(),
                'bell'
            ),
            make_stat(
                'Medication records',
                MedicationRecord.objects.count(),
                'file'
            ),
            make_stat(
                'Vaccination records',
                VaccinationRecord.objects.count(),
                'shield'
            ),
            make_stat(
                'Postnatal records',
                PostnatalRecord.objects.count(),
                'heart'
            ),
            make_stat(
                'Education articles',
                EducationalArticle.objects.count(),
                'file'
            ),
        ]

        appointments = Appointment.objects.all()
        tasks = FollowUpTask.objects.all()

        context['chart_data'] = get_status_summary(appointments)

        add_appointment_activities(activities, appointments)
        add_followup_activities(activities, tasks)

    # ========================================
    # DOCTOR DASHBOARD
    # ========================================

    elif user.role == 'doctor':

        appointments = Appointment.objects.filter(
            doctor=user
        )

        context['overview_title'] = 'My clinical overview'

        context['stats'] = [
            make_stat(
                'Assigned appointments',
                appointments.count(),
                'calendar'
            ),
            make_stat(
                'My patients',
                appointments.values(
                    'pregnancy__patient_id'
                ).distinct().count(),
                'users'
            ),
            make_stat(
                'Pregnancies managed',
                appointments.values(
                    'pregnancy_id'
                ).distinct().count(),
                'baby'
            ),
            make_stat(
                'Completed appointments',
                appointments.filter(status='completed').count(),
                'check'
            ),
        ]

        context['appointments'] = appointments.order_by(
            '-appointment_date'
        )[:10]

        context['chart_data'] = get_status_summary(appointments)

        add_appointment_activities(activities, appointments)

    # ========================================
    # HEALTH WORKER DASHBOARD
    # ========================================

    elif user.role == 'health_worker':

        tasks = FollowUpTask.objects.filter(
            assigned_worker=user
        )

        context['overview_title'] = 'My follow-up overview'

        context['stats'] = [
            make_stat(
                'Assigned tasks',
                tasks.count(),
                'clipboard'
            ),
            make_stat(
                'Patients assigned',
                tasks.values('patient_id').distinct().count(),
                'users'
            ),
            make_stat(
                'Completed tasks',
                tasks.filter(status='completed').count(),
                'check'
            ),
            make_stat(
                'Open tasks',
                tasks.filter(status='open').count(),
                'clock'
            ),
        ]

        context['tasks'] = tasks.order_by('due_date')

        context['chart_data'] = get_status_summary(tasks)

        add_followup_activities(activities, tasks)

    # ========================================
    # PATIENT DASHBOARD
    # ========================================

    elif user.role == 'patient':

        profile = PatientProfile.objects.filter(
            user=user
        ).first()

        context['profile'] = profile
        context['overview_title'] = 'My maternal care overview'

        reminders = Reminder.objects.filter(
            recipient=user
        )

        if profile:

            pregnancies = PregnancyProfile.objects.filter(
                patient=profile
            )

            appointments = Appointment.objects.filter(
                pregnancy__patient=profile
            )

            health_records = HealthRecord.objects.filter(
                pregnancy__patient=profile
            )

            context['pregnancies'] = pregnancies

            context['appointments'] = appointments.order_by(
                '-appointment_date'
            )[:5]

            context['stats'] = [
                make_stat(
                    'My pregnancies',
                    pregnancies.count(),
                    'baby'
                ),
                make_stat(
                    'My appointments',
                    appointments.count(),
                    'calendar'
                ),
                make_stat(
                    'My reminders',
                    reminders.count(),
                    'bell'
                ),
                make_stat(
                    'My health records',
                    health_records.count(),
                    'file'
                ),
            ]

            context['chart_data'] = get_status_summary(appointments)

            add_appointment_activities(activities, appointments)

        else:

            context['pregnancies'] = []
            context['appointments'] = []

            context['stats'] = [
                make_stat('My pregnancies', 0, 'baby'),
                make_stat('My appointments', 0, 'calendar'),
                make_stat('My reminders', reminders.count(), 'bell'),
                make_stat('My health records', 0, 'file'),
            ]

        context['reminders'] = reminders.order_by(
            'scheduled_at'
        )[:5]

        add_reminder_activities(activities, reminders)

    # ========================================
    # RECENT ACTIVITY
    # ========================================

    # Sort mixed date and datetime values safely.
    activities.sort(
        key=lambda item: (
            item['date'].isoformat() if item['date'] else ''
        ),
        reverse=True
    )

    context['activities'] = activities[:10]

    return render(request, 'core/dashboard.html', context)
<<<<<<< HEAD


@login_required
def service_reports(request):
    if not (request.user.is_staff or request.user.role == "admin"):
        from django.contrib import messages
        from django.shortcuts import redirect

        messages.error(request, "Reports are available to authorized staff only.")
        return redirect("dashboard")

    today = timezone.localdate()

    district_rows = list(
        PatientProfile.objects.values("district")
        .exclude(district="")
        .annotate(patient_count=Count("id"))
        .order_by("-patient_count", "district")
    )

    report = {
        "patients": PatientProfile.objects.count(),
        "ongoing_pregnancies": PregnancyProfile.objects.filter(
            status="ongoing"
        ).count(),
        "overdue_followups": FollowUpTask.objects.exclude(
            status__in=["completed", "cancelled"]
        ).filter(due_date__lt=today).count(),
        "missed_appointments": Appointment.objects.filter(
            status="missed"
        ).count(),
        "pending_referrals": Referral.objects.filter(
            status="pending"
        ).count(),
        "district_rows": district_rows,
    }

    return render(request, "core/reports.html", {"report": report})
=======
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
