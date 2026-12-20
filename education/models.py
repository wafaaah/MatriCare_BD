from django.db import models

class EducationalArticle(models.Model):
    title_en = models.CharField(max_length=200)
    title_bn = models.CharField(max_length=200, blank=True)
    content_en = models.TextField()
    content_bn = models.TextField(blank=True)
    is_published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title_en
