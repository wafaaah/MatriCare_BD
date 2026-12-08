from django.shortcuts import render
from .models import EducationalArticle

def article_list(request):
    articles = EducationalArticle.objects.filter(is_published=True).order_by('-created_at')
    return render(request, 'education/list.html', {'articles': articles})
