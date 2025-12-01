from django.db import models

class Skill(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Internship(models.Model):
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    duration = models.CharField(max_length=100)
    stipend = models.CharField(max_length=100)
    required_skills = models.ManyToManyField(Skill)
    status = models.CharField(max_length=20, default=
    "Open")

    def __str__(self):
        return f"{self.title} at {self.company}"
