from datetime import timedelta

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from facilities.models import Facility
from patients.models import PatientProfile
from pregnancies.models import PregnancyProfile
from reminders.models import Reminder
from .models import Appointment


class AppointmentWorkflowTests(TestCase):
    def setUp(self):
        self.patient_user = User.objects.create_user(
            username="patient_one",
            password="test-pass-123",
            role="patient",
        )
        self.other_patient_user = User.objects.create_user(
            username="patient_two",
            password="test-pass-123",
            role="patient",
        )
        self.doctor = User.objects.create_user(
            username="doctor_one",
            password="test-pass-123",
            role="doctor",
        )
        self.other_doctor = User.objects.create_user(
            username="doctor_two",
            password="test-pass-123",
            role="doctor",
        )

        self.patient = PatientProfile.objects.create(user=self.patient_user)
        self.other_patient = PatientProfile.objects.create(
            user=self.other_patient_user
        )
        self.pregnancy = PregnancyProfile.objects.create(
            patient=self.patient
        )
        self.other_pregnancy = PregnancyProfile.objects.create(
            patient=self.other_patient
        )
        self.facility = Facility.objects.create(
            name="Test Maternity Clinic",
            facility_type="clinic",
            district="Dhaka",
            address="Test address",
        )

        self.appointment = Appointment.objects.create(
            pregnancy=self.pregnancy,
            doctor=self.doctor,
            facility=self.facility,
            appointment_date=timezone.now() + timedelta(days=2),
        )
        self.other_appointment = Appointment.objects.create(
            pregnancy=self.other_pregnancy,
            appointment_date=timezone.now() + timedelta(days=3),
        )

    def test_patient_sees_only_own_appointments(self):
        self.client.force_login(self.patient_user)

        response = self.client.get(reverse("appointment_list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Maternity Clinic")
        self.assertNotContains(response, "patient_two")

    def test_patient_can_request_appointment_with_doctor(self):
        self.client.force_login(self.patient_user)
        appointment_date = (
            timezone.localtime() + timedelta(days=5)
        ).strftime("%Y-%m-%dT%H:%M")

        response = self.client.post(
            reverse("appointment_add", args=[self.pregnancy.id]),
            {
                "facility": self.facility.id,
                "doctor": self.doctor.id,
                "appointment_date": appointment_date,
                "purpose": "Antenatal care visit",
                "patient_note": "Please confirm the appointment.",
            },
        )

        self.assertRedirects(response, reverse("appointment_list"))
        appointment = Appointment.objects.get(
            patient_note="Please confirm the appointment."
        )
        self.assertEqual(appointment.doctor, self.doctor)
        self.assertEqual(appointment.status, "requested")
        self.assertTrue(
            Reminder.objects.filter(recipient=self.patient_user).exists()
        )

    def test_assigned_doctor_can_confirm_request(self):
        self.client.force_login(self.doctor)

        response = self.client.post(
            reverse(
                "appointment_update_status",
                args=[self.appointment.id],
            ),
            {"status": "confirmed"},
        )

        self.assertRedirects(response, reverse("appointment_list"))
        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.status, "confirmed")

    def test_unassigned_doctor_cannot_confirm_request(self):
        self.client.force_login(self.other_doctor)

        self.client.post(
            reverse(
                "appointment_update_status",
                args=[self.appointment.id],
            ),
            {"status": "confirmed"},
        )

        self.appointment.refresh_from_db()
        self.assertEqual(self.appointment.status, "requested")

    def test_patient_cannot_cancel_another_patients_request(self):
        self.client.force_login(self.patient_user)

        self.client.post(
            reverse(
                "appointment_update_status",
                args=[self.other_appointment.id],
            ),
            {"status": "cancelled"},
        )

        self.other_appointment.refresh_from_db()
        self.assertEqual(self.other_appointment.status, "requested")