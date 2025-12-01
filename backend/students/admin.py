from django.contrib import admin
from .models import StudentProfile

# This "registers" your model with the admin site
@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'full_name', 'major', 'gpa']
search_fields = ('user__username', 'full_name', 'major')


