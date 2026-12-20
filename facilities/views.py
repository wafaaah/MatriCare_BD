from django.shortcuts import render
from .models import Facility

def facility_list(request):
    facilities = Facility.objects.filter(is_active=True).order_by('district','name')
    district = request.GET.get('district', '').strip()
    facility_type = request.GET.get('type', '').strip()
    if district:
        facilities = facilities.filter(district__icontains=district)
    if facility_type:
        facilities = facilities.filter(facility_type=facility_type)
    return render(request, 'facilities/list.html', {
        'facilities': facilities,
        'district': district,
        'selected_type': facility_type,
        'facility_types': Facility.FACILITY_TYPES,
    })
