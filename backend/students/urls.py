from django.urls import path
from . import views
from .views import (
    dashboard_view,
    student_profile_view,
    student_login_view,
    student_register_view, 
    internship_profile_view,
    skill_gap_view,
    chatbot_ui_view,
)
urlpatterns = [
    path('dashboard/', dashboard_view, name='dashboard'),
    path('profile/', student_profile_view, name='student_profile'),
    path('internships/profile/', internship_profile_view, name='internship_profile'),
    path('skill-gap/', skill_gap_view, name='skill_gap'),
    path('chatbot/', chatbot_ui_view, name='chatbot_ui'),
    path('chatbot-api/', views.chatbot_api_view, name='chatbot_api'),
    path('login/', student_login_view, name='login'),
    path('register/', student_register_view, name='register'), 
]

