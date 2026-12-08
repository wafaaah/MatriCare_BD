from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import PostnatalRecord

@login_required
def postnatal_list(request):
    user = request.user
    if user.role == 'patient':
        records = PostnatalRecord.objects.filter(pregnancy__patient__user=user)
    elif user.role == 'doctor':
        records = PostnatalRecord.objects.filter(pregnancy__appointments__doctor=user).distinct()
    elif user.role == 'health_worker':
        records = PostnatalRecord.objects.filter(pregnancy__patient__followup_tasks__assigned_worker=user).distinct()
    elif user.is_staff:
        records = PostnatalRecord.objects.all()
    else:
        records = PostnatalRecord.objects.none()
    return render(request, 'postnatal/list.html', {'records': records})
