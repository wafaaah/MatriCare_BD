from django.db import models
from pregnancies.models import PregnancyProfile

<<<<<<< HEAD

class PostnatalRecord(models.Model):
    pregnancy = models.OneToOneField(
        PregnancyProfile,
        on_delete=models.CASCADE,
        related_name="postnatal_record",
    )
=======
class PostnatalRecord(models.Model):
    pregnancy = models.OneToOneField(PregnancyProfile, on_delete=models.CASCADE, related_name='postnatal_record')
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
    delivery_date = models.DateField(null=True, blank=True)
    delivery_location = models.CharField(max_length=180, blank=True)
    maternal_followup_notes = models.TextField(blank=True)
    newborn_followup_notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
<<<<<<< HEAD

    def __str__(self):
        return f"Postnatal record: {self.pregnancy}"


class PostnatalCheckIn(models.Model):
    PERSON_CHOICES = [
        ("mother", "Mother"),
        ("newborn", "Newborn"),
    ]
    STATUS_CHOICES = [
        ("planned", "Planned"),
        ("completed", "Completed"),
        ("missed", "Missed"),
    ]

    record = models.ForeignKey(
        PostnatalRecord,
        on_delete=models.CASCADE,
        related_name="checkins",
    )
    person = models.CharField(max_length=12, choices=PERSON_CHOICES)
    scheduled_date = models.DateField()
    status = models.CharField(
        max_length=12,
        choices=STATUS_CHOICES,
        default="planned",
    )
=======
    def __str__(self):
        return f'Postnatal record: {self.pregnancy}'


class PostnatalCheckIn(models.Model):
    PERSON_CHOICES = [('mother', 'Mother'), ('newborn', 'Newborn')]
    STATUS_CHOICES = [('planned', 'Planned'), ('completed', 'Completed'), ('missed', 'Missed')]
    record = models.ForeignKey(PostnatalRecord, on_delete=models.CASCADE, related_name='checkins')
    person = models.CharField(max_length=12, choices=PERSON_CHOICES)
    scheduled_date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default='planned')
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
<<<<<<< HEAD
        ordering = ["scheduled_date", "person"]

    def __str__(self):
        return f"{self.get_person_display()} check-in: {self.scheduled_date}"
=======
        ordering = ['scheduled_date', 'person']

    def __str__(self):
        return f'{self.get_person_display()} check-in: {self.scheduled_date}'
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
