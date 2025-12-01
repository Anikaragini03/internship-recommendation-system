from django.contrib import admin
from .models import Internship, Skill

@admin.register(Internship)
class InternshipAdmin(admin.ModelAdmin):
    list_display = (
        'company',
        'title',
        'location',
        'duration',
        'stipend',
        'get_required_skills',
        'status'
    )
    search_fields = ('company', 'title')

    def get_required_skills(self, obj):
        return ", ".join(skill.name for skill in obj.required_skills.all())
    get_required_skills.short_description = 'Required Skills'

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
