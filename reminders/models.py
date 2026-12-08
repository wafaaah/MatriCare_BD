from django.conf import settings
from django.db import models

class Reminder(models.Model):
    TYPES = [('appointment','Appointment'),('medication','Medication'),('vaccination','Vaccination'),('followup','Follow-up'),('general','General')]
    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='reminders')
    reminder_type = models.CharField(max_length=20, choices=TYPES, default='general')
    message = models.CharField(max_length=250)
    scheduled_at = models.DateTimeField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.message
