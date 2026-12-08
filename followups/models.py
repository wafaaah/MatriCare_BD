from django.conf import settings
from django.db import models
from patients.models import PatientProfile

class FollowUpTask(models.Model):
    STATUS = [('open','Open'),('in_progress','In progress'),('completed','Completed'),('cancelled','Cancelled')]
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='followup_tasks')
    assigned_worker = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, limit_choices_to={'role':'health_worker'})
    task_title = models.CharField(max_length=180)
    due_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default='open')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.task_title

class Referral(models.Model):
    STATUS = [('pending','Pending'),('accepted','Accepted'),('completed','Completed'),('cancelled','Cancelled')]
    patient = models.ForeignKey(PatientProfile, on_delete=models.CASCADE, related_name='referrals')
    referred_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    facility = models.ForeignKey('facilities.Facility', on_delete=models.SET_NULL, null=True, blank=True)
    reason_for_referral = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Referral for {self.patient}'
