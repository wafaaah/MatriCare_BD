from django.shortcuts import render
from .models import Facility

def facility_list(request):
    facilities = Facility.objects.filter(is_active=True).order_by('district','name')
    return render(request, 'facilities/list.html', {'facilities': facilities})
