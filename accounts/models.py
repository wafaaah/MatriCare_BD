from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    ROLE_CHOICES = [
        ('patient', 'Patient'), ('doctor', 'Doctor'),
        ('health_worker', 'Community Health Worker'), ('admin', 'Administrator'),
    ]
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='patient')
    phone = models.CharField(max_length=20, blank=True)
    preferred_language = models.CharField(max_length=2, choices=[('en','English'),('bn','বাংলা')], default='en')

    def __str__(self):
        return f'{self.username} ({self.get_role_display()})'
