from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated  # Enforces login
from django.shortcuts import render

def chatbot_ui(request):
    return render(request, "chatbot.html")

from backend.students.models import StudentProfile
from backend.internships.models import Internship

class ChatbotAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Only logged-in users get personalized answers

    def post(self, request):
        user_input = request.data.get('message', '').lower()
        reply = "Hi. Please ask about internships or mention your skills."

        # Get the student's skills
        try:
            profile = StudentProfile.objects.get(user=request.user)
            skills = profile.skills  # e.g., "Python, Excel, Communication"
        except StudentProfile.DoesNotExist:
            reply = "No profile found. Please complete your student profile for personalized suggestions."
            return Response({'reply': reply})

        # Personalized recommendation logic
        if "internship" in user_input and skills:
            # Match student's first skill to internship required skills
            main_skill = skills.split(',')[0].strip()
            match = Internship.objects.filter(skills_required__icontains=main_skill).first()
            if match:
                reply = f"Based on your skill '{main_skill}', I recommend: {match.title} at {match.company_name} ({match.location}). Required skills: {match.skills_required}"
            else:
                reply = f"No current internships match your main skill '{main_skill}'."
        elif "skill" in user_input:
            reply = f"Your profile lists these skills: {skills}."
        else:
            reply = "Please ask for internships or mention your skills for personalized advice."

        return Response({'reply': reply})
from django.shortcuts import render

def chatbot_ui(request):
    return render(request, "chatbot.html")
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from backend.internships.models import Internship
from backend.students.models import StudentProfile

class SkillGapAPIView(APIView):
    permission_classes = [IsAuthenticated]  # Only for logged-in students

    def post(self, request):
        internship_id = request.data.get('internship_id')
        if not internship_id:
            return Response({'error': 'Internship ID required.'}, status=400)
        try:
            internship = Internship.objects.get(id=internship_id)
        except Internship.DoesNotExist:
            return Response({'error': 'Internship not found.'}, status=404)
        try:
            profile = StudentProfile.objects.get(user=request.user)
        except StudentProfile.DoesNotExist:
            return Response({'error': 'Student profile not found.'}, status=404)
        
        # Convert both skill sets to lowercase lists for comparison
        student_skills = [
            s.strip().lower() for s in (profile.skills or "").split(",") if s.strip()
        ]
        req_skills = [
            s.strip().lower() for s in (internship.skills_required or "").split(",") if s.strip()
        ]

        gap = [skill for skill in req_skills if skill not in student_skills]
        has_gap = len(gap) > 0

        return Response({
            "internship": internship.title,
            "required_skills": req_skills,
            "student_skills": student_skills,
            "missing_skills": gap,
            "has_gap": has_gap,
            "message": (
                "Great! You have all the required skills for this internship."
                if not has_gap else
                f"To be a stronger candidate, learn: {', '.join(gap)}"
            )
        })
from django.shortcuts import render

def skill_gap_view(request):
    return render(request, 'skill_gap.html')
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect
from django.contrib import messages

def student_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/api/recommendations/skill-gap-ui/')  # or your app's home page
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'student_login.html')
