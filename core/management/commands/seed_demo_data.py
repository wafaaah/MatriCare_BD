from datetime import date, datetime, time, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from appointments.models import Appointment, DoctorAvailability
from education.models import EducationalArticle
from facilities.models import Facility
from followups.models import FollowUpTask, Referral
from health_records.models import (
    HealthRecord,
    MedicationRecord,
    VaccinationRecord,
)
from patients.models import PatientProfile
from postnatal.models import PostnatalCheckIn, PostnatalRecord
from pregnancies.models import PregnancyProfile
from reminders.models import Reminder


User = get_user_model()
DEMO_PASSWORD = "MatriCareDemo2026!"

DISTRICTS = [
    "Dhaka",
    "Chattogram",
    "Rajshahi",
    "Khulna",
    "Sylhet",
    "Barishal",
    "Rangpur",
    "Mymensingh",
    "Cumilla",
    "Gazipur",
    "Narayanganj",
    "Jashore",
    "Bogura",
    "Cox's Bazar",
    "Tangail",
]

PATIENT_NAMES = [
    ("Ayesha", "Rahman"),
    ("Farzana", "Islam"),
    ("Nusrat", "Jahan"),
    ("Sadia", "Akter"),
    ("Maliha", "Khan"),
    ("Sumaiya", "Begum"),
    ("Tania", "Sultana"),
    ("Rima", "Chowdhury"),
    ("Nabila", "Hossain"),
    ("Sharmeen", "Ahmed"),
    ("Jannat", "Karim"),
    ("Mim", "Das"),
    ("Roksana", "Yasmin"),
    ("Sanjida", "Alam"),
    ("Anika", "Roy"),
]

DOCTOR_NAMES = [
    ("Nadia", "Sultana"),
    ("Farid", "Hossain"),
    ("Tasnim", "Ahmed"),
    ("Reza", "Karim"),
    ("Maliha", "Chowdhury"),
    ("Sabbir", "Rahman"),
    ("Samira", "Akter"),
    ("Imran", "Khan"),
    ("Lubna", "Begum"),
    ("Arif", "Islam"),
    ("Moumita", "Das"),
    ("Shafiq", "Alam"),
    ("Rumana", "Jahan"),
    ("Tareq", "Hasan"),
    ("Shaila", "Roy"),
]

WORKER_NAMES = [
    ("Morsheda", "Begum"),
    ("Nasima", "Akter"),
    ("Rashida", "Khatun"),
    ("Parvin", "Yasmin"),
    ("Amina", "Sultana"),
    ("Salma", "Rahman"),
    ("Julekha", "Begum"),
    ("Farida", "Islam"),
    ("Kohinoor", "Akter"),
    ("Laila", "Khan"),
    ("Shahnaz", "Jahan"),
    ("Razia", "Ahmed"),
    ("Mahmuda", "Hossain"),
    ("Sabina", "Chowdhury"),
    ("Nargis", "Alam"),
]

FACILITY_NAMES = [
    "Demo Dhaka Maternal and Child Health Centre",
    "Demo Chattogram Community Clinic",
    "Demo Rajshahi Women's Health Centre",
    "Demo Khulna Maternal Care Clinic",
    "Demo Sylhet Family Health Centre",
    "Demo Barishal Community Health Clinic",
    "Demo Rangpur Maternal Support Centre",
    "Demo Mymensingh Women's Clinic",
    "Demo Cumilla Community Health Centre",
    "Demo Gazipur Maternal Care Centre",
    "Demo Narayanganj Family Clinic",
    "Demo Jashore Women's Health Centre",
    "Demo Bogura Maternal and Child Clinic",
    "Demo Cox's Bazar Community Clinic",
    "Demo Tangail Family Health Centre",
]

FACILITY_TYPES = [
    "hospital",
    "community",
    "clinic",
    "clinic",
    "hospital",
    "community",
    "clinic",
    "hospital",
    "community",
    "clinic",
    "hospital",
    "clinic",
    "community",
    "clinic",
    "hospital",
]

ARTICLE_TOPICS = [
    ("Getting ready for an antenatal visit", "গর্ভকালীন চেকআপের প্রস্তুতি"),
    ("When to seek urgent pregnancy care", "কখন জরুরি চিকিৎসা নিতে হবে"),
    ("Planning transport for delivery", "প্রসবের যাতায়াত পরিকল্পনা"),
    ("Keeping pregnancy records together", "গর্ভাবস্থার তথ্য একসঙ্গে রাখা"),
    ("Preparing an emergency contact card", "জরুরি যোগাযোগ কার্ড তৈরি"),
    ("Questions to ask at a check-up", "চেকআপে যে প্রশ্নগুলো করবেন"),
    ("Planning a trusted birth companion", "বিশ্বস্ত প্রসবসঙ্গী নির্বাচন"),
    ("Preparing for a postnatal visit", "প্রসব-পরবর্তী চেকআপের প্রস্তুতি"),
    ("Newborn follow-up planning", "নবজাতকের পরবর্তী চেকআপ"),
    ("Discussing medicines with a clinician", "চিকিৎসকের সঙ্গে ওষুধ নিয়ে আলোচনা"),
    ("Keeping vaccination records", "টিকার তথ্য সংরক্ষণ"),
    ("Finding local maternal health services", "স্থানীয় মাতৃস্বাস্থ্যসেবা খোঁজা"),
    ("Family support during pregnancy", "গর্ভাবস্থায় পরিবারের সহায়তা"),
    ("Mental wellbeing and support", "মানসিক সুস্থতা ও সহায়তা"),
    ("Making a practical birth plan", "বাস্তবসম্মত প্রসব পরিকল্পনা"),
]

FOLLOWUP_TITLES = [
    "Confirm next antenatal appointment",
    "Check transport plan with family",
    "Share facility directions with patient",
    "Confirm preferred reminder language",
    "Review emergency contact information",
    "Check whether appointment time is suitable",
    "Discuss questions for the next clinic visit",
    "Confirm birth companion availability",
    "Check referral facility contact details",
    "Follow up after missed appointment",
    "Review patient’s care coordination consent",
    "Confirm postnatal visit arrangements",
    "Check newborn follow-up date",
    "Remind patient to bring care records",
    "Follow up on facility referral",
]

REFERRAL_REASONS = [
    "Demo referral for a routine antenatal assessment.",
    "Demo referral to discuss a patient-reported concern with a clinician.",
    "Demo referral for review of the current birth preparedness plan.",
    "Demo referral for a requested maternal health consultation.",
    "Demo referral for follow-up after a missed appointment.",
    "Demo referral to confirm suitable local maternity services.",
    "Demo referral for review of an antenatal care record.",
    "Demo referral to plan follow-up with the receiving facility.",
    "Demo referral for a postnatal care appointment.",
    "Demo referral to discuss the patient’s questions with a provider.",
    "Demo referral for a routine maternal health check-in.",
    "Demo referral to coordinate care at a nearby facility.",
    "Demo referral for clinician review of a recorded measurement.",
    "Demo referral to confirm postnatal follow-up arrangements.",
    "Demo referral for a routine care coordination review.",
]

RECORD_SUMMARIES = [
    "Demo check-in: patient questions noted for clinician discussion.",
    "Demo measurement entry: recorded for workflow demonstration.",
    "Demo visit note: routine follow-up was discussed.",
    "Demo lab entry: placeholder record for interface testing.",
    "Demo check-in: appointment plan reviewed with the patient.",
    "Demo measurement entry: sample value for display testing.",
    "Demo provider note: follow-up timing was discussed.",
    "Demo lab entry: synthetic record, not a real test result.",
    "Demo check-in: patient’s care questions were recorded.",
    "Demo measurement entry: sample data for dashboard display.",
    "Demo provider note: facility contact details were reviewed.",
    "Demo lab entry: fictional placeholder for workflow testing.",
    "Demo check-in: care coordination needs were discussed.",
    "Demo measurement entry: synthetic sample record.",
    "Demo provider note: next visit plan was recorded.",
]

MEDICATION_NAMES = [
    "Demo prenatal supplement A",
    "Demo prenatal supplement B",
    "Demo iron supplement entry",
    "Demo folic acid entry",
    "Demo calcium supplement entry",
    "Demo clinician-prescribed medicine A",
    "Demo clinician-prescribed medicine B",
    "Demo prenatal supplement C",
    "Demo vitamin supplement entry",
    "Demo iron supplement entry 2",
    "Demo folic acid entry 2",
    "Demo calcium supplement entry 2",
    "Demo clinician-prescribed medicine C",
    "Demo prenatal supplement D",
    "Demo vitamin supplement entry 2",
]

VACCINE_NAMES = [
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
    "Td vaccination",
]


def set_demo_password(user):
    """Set the shared password for synthetic demo accounts."""
    user.set_password(DEMO_PASSWORD)
    user.save(update_fields=["password"])


def next_weekday(weekday, hour=9):
    day = timezone.localdate()

    while day.weekday() != weekday:
        day += timedelta(days=1)

    local_datetime = datetime.combine(day, time(hour, 0))
    return timezone.make_aware(local_datetime)


class Command(BaseCommand):
    help = "Create fictional MatriCare demo records."

    def handle(self, *args, **options):
        today = timezone.localdate()

        patients = []
        doctors = []
        workers = []
        profiles = []
        facilities = []

        # Create demo patient users and profiles.
        for index, (first_name, last_name) in enumerate(
            PATIENT_NAMES,
            start=1,
        ):
            user, _ = User.objects.get_or_create(
                username=f"demo_patient_{index:02d}",
                defaults={
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": f"patient{index:02d}@example.test",
                    "role": "patient",
                    "phone": f"+880170000{index:04d}",
                    "preferred_language": "bn" if index % 2 else "en",
                },
            )
            set_demo_password(user)
            patients.append(user)

            profile, _ = PatientProfile.objects.get_or_create(
                user=user,
                defaults={
                    "date_of_birth": date(
                        1992 + index % 8,
                        1 + index % 12,
                        10,
                    ),
                    "address": (
                        f"Fictional demo address {index}, "
                        f"{DISTRICTS[index - 1]}, Bangladesh"
                    ),
                    "district": DISTRICTS[index - 1],
                    "emergency_contact": f"+880180000{index:04d}",
                    "consent_to_care_coordination": True,
                    "planned_birth_facility": FACILITY_NAMES[index - 1],
                    "transport_plan": (
                        "Family-arranged transport; confirm arrangements "
                        "with the facility before travel."
                    ),
                    "birth_companion": "Trusted family member",
                },
            )
            profiles.append(profile)

        # Create demo doctors.
        for index, (first_name, last_name) in enumerate(
            DOCTOR_NAMES,
            start=1,
        ):
            doctor, _ = User.objects.get_or_create(
                username=f"demo_doctor_{index:02d}",
                defaults={
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": f"doctor{index:02d}@example.test",
                    "role": "doctor",
                    "phone": f"+880190000{index:04d}",
                    "is_active": True,
                },
            )
            set_demo_password(doctor)
            doctors.append(doctor)

        # Create demo community health workers.
        for index, (first_name, last_name) in enumerate(
            WORKER_NAMES,
            start=1,
        ):
            worker, _ = User.objects.get_or_create(
                username=f"demo_worker_{index:02d}",
                defaults={
                    "first_name": first_name,
                    "last_name": last_name,
                    "email": f"worker{index:02d}@example.test",
                    "role": "health_worker",
                    "phone": f"+880160000{index:04d}",
                    "is_active": True,
                },
            )
            set_demo_password(worker)
            workers.append(worker)

        # Create fictional facilities across different districts.
        for index, district in enumerate(DISTRICTS, start=1):
            facility, _ = Facility.objects.get_or_create(
                name=FACILITY_NAMES[index - 1],
                defaults={
                    "facility_type": FACILITY_TYPES[index - 1],
                    "district": district,
                    "address": (
                        f"Fictional demo address {index}, "
                        f"{district}, Bangladesh"
                    ),
                    "phone": f"+880250000{index:04d}",
                    "latitude": Decimal("23.810300") + Decimal(index) / 100,
                    "longitude": Decimal("90.412500") + Decimal(index) / 100,
                    "is_active": True,
                },
            )
            facilities.append(facility)

        # Give each patient one ongoing pregnancy and one completed pregnancy.
        ongoing_pregnancies = []
        completed_pregnancies = []

        for index, profile in enumerate(profiles, start=1):
            last_period = today - timedelta(days=40 + index * 12)

            current_pregnancy, _ = PregnancyProfile.objects.get_or_create(
                patient=profile,
                pregnancy_number=1,
                defaults={
                    "last_menstrual_period": last_period,
                    "due_date_source": "Fictional demo estimate based on LMP",
                    "status": "ongoing",
                    "notes": (
                        "Synthetic demo record for application testing; "
                        "not clinical advice."
                    ),
                },
            )
            ongoing_pregnancies.append(current_pregnancy)

            previous_pregnancy, _ = PregnancyProfile.objects.get_or_create(
                patient=profile,
                pregnancy_number=2,
                defaults={
                    "last_menstrual_period": (
                        today - timedelta(days=500 + index)
                    ),
                    "due_date_source": "Fictional completed demo record",
                    "status": "completed",
                    "notes": (
                        "Synthetic completed record for postnatal "
                        "workflow demonstration."
                    ),
                },
            )
            completed_pregnancies.append(previous_pregnancy)

        # Create one weekly availability schedule for each demo doctor.
        for index, doctor in enumerate(doctors):
            DoctorAvailability.objects.get_or_create(
                doctor=doctor,
                facility=facilities[index],
                weekday=index % 7,
                start_time=time(9, 0),
                defaults={
                    "end_time": time(13, 0),
                    "slot_minutes": 30,
                    "is_active": True,
                },
            )

        # Create connected appointment and care records.
        for index in range(15):
            number = index + 1
            profile = profiles[index]
            patient = patients[index]
            pregnancy = ongoing_pregnancies[index]
            doctor = doctors[index]
            worker = workers[index]
            facility = facilities[index]

            appointment_date = next_weekday(index % 7, 9)

            Appointment.objects.get_or_create(
                pregnancy=pregnancy,
                appointment_date=appointment_date,
                purpose="Antenatal care visit",
                defaults={
                    "doctor": doctor,
                    "facility": facility,
                    "status": "requested",
                    "patient_note": (
                        "Synthetic demo request. The care team should "
                        "confirm the appointment details."
                    ),
                },
            )

            FollowUpTask.objects.get_or_create(
                patient=profile,
                task_title=FOLLOWUP_TITLES[index],
                defaults={
                    "assigned_worker": worker,
                    "due_date": today + timedelta(days=number),
                    "status": "open" if index % 3 else "in_progress",
                    "notes": (
                        "Fictional coordination task for demonstrating "
                        "the follow-up workflow."
                    ),
                },
            )

            Referral.objects.get_or_create(
                patient=profile,
                reason_for_referral=REFERRAL_REASONS[index],
                defaults={
                    "referred_by": worker,
                    "facility": facility,
                    "status": "pending" if index % 2 else "accepted",
                },
            )

            HealthRecord.objects.get_or_create(
                pregnancy=pregnancy,
                summary=RECORD_SUMMARIES[index],
                defaults={
                    "created_by": doctor,
                    "record_type": [
                        "checkup",
                        "measurement",
                        "note",
                        "lab",
                    ][index % 4],
                    "recorded_at": timezone.now() - timedelta(days=number),
                    "blood_pressure": (
                        f"{110 + index % 15}/{70 + index % 10}"
                    ),
                    "weight_kg": Decimal("54.00") + Decimal(index),
                },
            )

            MedicationRecord.objects.get_or_create(
                pregnancy=pregnancy,
                name=MEDICATION_NAMES[index],
                defaults={
                    "dosage_instructions": (
                        "Demo entry only. Follow instructions from "
                        "the prescribing clinician."
                    ),
                    "schedule": "As recorded by the demo care team",
                    "prescribed_by": doctor,
                    "start_date": today - timedelta(days=number),
                    "note": (
                        "Fictional medication record for interface testing; "
                        "not a treatment recommendation."
                    ),
                },
            )

            VaccinationRecord.objects.get_or_create(
                pregnancy=pregnancy,
                vaccine_name=f"{VACCINE_NAMES[index]} · demo {number:02d}",
                defaults={
                    "due_date": today + timedelta(days=number * 2),
                    "note": (
                        "Synthetic tracking entry. Confirm vaccination "
                        "timing with a qualified health professional."
                    ),
                },
            )

            reminder_type = [
                "appointment",
                "medication",
                "vaccination",
                "followup",
                "general",
            ][index % 5]

            Reminder.objects.get_or_create(
                recipient=patient,
                message=(
                    f"Demo {reminder_type} reminder: "
                    f"please review your care plan, record {number:02d}."
                ),
                defaults={
                    "reminder_type": reminder_type,
                    "scheduled_at": (
                        timezone.now() + timedelta(days=number)
                    ),
                    "is_read": False,
                },
            )

            postnatal_pregnancy = completed_pregnancies[index]
            postnatal_record, _ = PostnatalRecord.objects.get_or_create(
                pregnancy=postnatal_pregnancy,
                defaults={
                    "delivery_date": today - timedelta(days=60 + number),
                    "delivery_location": facility.name,
                    "maternal_followup_notes": (
                        "Fictional demo note: routine postnatal follow-up "
                        "is planned."
                    ),
                    "newborn_followup_notes": (
                        "Fictional demo note: newborn follow-up "
                        "arrangements are recorded."
                    ),
                },
            )

            PostnatalCheckIn.objects.get_or_create(
                record=postnatal_record,
                person="mother",
                scheduled_date=today + timedelta(days=number),
                defaults={
                    "status": "planned",
                    "notes": (
                        "Demo check-in. Confirm arrangements with the "
                        "health worker."
                    ),
                },
            )

        # Create 15 published English and Bangla educational articles.
        for index, (title_en, title_bn) in enumerate(
            ARTICLE_TOPICS,
            start=1,
        ):
            EducationalArticle.objects.get_or_create(
                title_en=f"Demo {index:02d}: {title_en}",
                defaults={
                    "title_bn": title_bn,
                    "content_en": (
                        "This is fictional demonstration content for the "
                        "MatriCare education section. It provides general "
                        "information only. For personal care questions, "
                        "contact a qualified healthcare professional."
                    ),
                    "content_bn": (
                        "এটি মাতৃকেয়ার শিক্ষামূলক অংশের জন্য নমুনা তথ্য। "
                        "ব্যক্তিগত স্বাস্থ্য পরামর্শের জন্য যোগ্য "
                        "স্বাস্থ্যকর্মীর সঙ্গে যোগাযোগ করুন।"
                    ),
                    "is_published": True,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Synthetic demo data is ready. "
                f"Demo account password: {DEMO_PASSWORD}"
            )
        )