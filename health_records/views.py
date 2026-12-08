from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import HealthRecord

@login_required
def record_list(request):
    user = request.user
    if user.role == 'patient':
        records = HealthRecord.objects.filter(pregnancy__patient__user=user)
    elif user.role == 'doctor':
        # Doctors can see records only for pregnancies linked to their appointments.
        records = HealthRecord.objects.filter(pregnancy__appointments__doctor=user).distinct()
    elif user.is_staff:
        records = HealthRecord.objects.all()
    else:
        records = HealthRecord.objects.none()
    return render(request, 'health_records/list.html', {'records': records.select_related('pregnancy')})
