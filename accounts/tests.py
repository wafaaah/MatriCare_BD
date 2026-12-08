from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model

class RegistrationTests(TestCase):
    def test_registration_page_loads(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_registration_creates_patient(self):
        response = self.client.post(reverse('register'), {
            'username':'samplemother','first_name':'Sample','last_name':'Mother',
            'email':'sample@example.test','phone':'',
            'password1':'StrongDemoPass!2026','password2':'StrongDemoPass!2026'
        })
        self.assertEqual(response.status_code, 302)
        user = get_user_model().objects.get(username='samplemother')
        self.assertEqual(user.role, 'patient')
