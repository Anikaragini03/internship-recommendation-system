from django.conf import settings
from django.db import models

class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=150, blank=True)
    major = models.CharField(max_length=150, blank=True)
    gpa = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    city = models.CharField(max_length=100, blank=True)
    about = models.TextField(blank=True)          # <- new
    skills_text = models.TextField(blank=True)    # <- new
def __str__(self):
        return f"{self.user.username} profile"