<<<<<<< HEAD
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from facilities.models import Facility
=======
from datetime import date, datetime, time, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from facilities.models import Facility
from appointments.models import Appointment
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32

class Command(BaseCommand):
    help = 'Create synthetic MatriCare BD demo accounts and sample records.'

    def handle(self, *args, **options):
        User = get_user_model()
        demo_users = [
            ('demo_patient', 'patient'),
            ('demo_doctor', 'doctor'),
            ('demo_worker', 'health_worker'),
        ]
        created = {}
        for username, role in demo_users:
            user, was_created = User.objects.get_or_create(username=username, defaults={'role': role, 'email': username + '@example.test'})
            if was_created:
                user.set_password('DemoPass123!')
                user.save()
            created[username] = user
<<<<<<< HEAD
        patient, _ = PatientProfile.objects.get_or_create(user=created['demo_patient'], defaults={'district':'Chattogram', 'address':'Synthetic demo address', 'consent_to_care_coordination':True})
        PregnancyProfile.objects.get_or_create(patient=patient, pregnancy_number=1, defaults={'last_menstrual_period':date.today()-timedelta(days=70)})
        Facility.objects.get_or_create(name='Demo Community Clinic', defaults={'facility_type':'community','district':'Chattogram','address':'Synthetic demo location'})
        self.stdout.write(self.style.SUCCESS('Synthetic demo data ready. Demo password: DemoPass123!'))
=======
        patient, _ = PatientProfile.objects.get_or_create(
            user=created['demo_patient'],
            defaults={
                'district': 'Chattogram',
                'address': 'Synthetic demo address',
                'consent_to_care_coordination': True,
            },
        )
        pregnancy, _ = PregnancyProfile.objects.get_or_create(
            patient=patient,
            pregnancy_number=1,
            defaults={'last_menstrual_period': date.today() - timedelta(days=70)},
        )
        facility, _ = Facility.objects.get_or_create(
            name='Demo Community Clinic',
            defaults={
                'facility_type': 'community',
                'district': 'Chattogram',
                'address': 'Synthetic demo location',
            },
        )
        appointment_date = timezone.make_aware(
            datetime.combine(date.today() + timedelta(days=4), time(hour=10))
        )
        Appointment.objects.get_or_create(
            pregnancy=pregnancy,
            facility=facility,
            purpose='Routine antenatal care visit',
            defaults={
                'doctor': created['demo_doctor'],
                'appointment_date': appointment_date,
                'status': 'confirmed',
                'patient_note': 'Synthetic sample appointment for demonstration.',
            },
        )
        self.stdout.write(self.style.SUCCESS(
            'Synthetic patient, pregnancy, clinic, and appointment data are ready. '
            'Demo password: DemoPass123!'
        ))
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
