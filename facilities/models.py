from django.db import models

class Facility(models.Model):
    FACILITY_TYPES = [('hospital','Hospital'),('clinic','Clinic'),('community','Community Clinic'),('other','Other')]
    name = models.CharField(max_length=180)
    facility_type = models.CharField(max_length=20, choices=FACILITY_TYPES, default='clinic')
    district = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=30, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name
