from django.db import models
from pregnancies.models import PregnancyProfile

class PostnatalRecord(models.Model):
    pregnancy = models.OneToOneField(PregnancyProfile, on_delete=models.CASCADE, related_name='postnatal_record')
    delivery_date = models.DateField(null=True, blank=True)
    delivery_location = models.CharField(max_length=180, blank=True)
    maternal_followup_notes = models.TextField(blank=True)
    newborn_followup_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f'Postnatal record: {self.pregnancy}'
