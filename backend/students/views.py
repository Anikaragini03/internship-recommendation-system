import json
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt 
from django.contrib.auth import authenticate, login, get_user_model
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import StudentProfile
from django.conf import settings
from openai import OpenAI
from backend.internships.models import Internship  # adjust import path if different


User = get_user_model()

client = OpenAI(api_key=settings.OPENAI_API_KEY)
# ----------------------
# AUTH VIEWS
# ----------------------

def student_login_view(request):
    """
    Handle student login and redirect to dashboard on success.
    Template: student_login.html
    """
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")  # name in students/urls.py
        else:
            return render(
                request,
                "student_login.html",
                {"error": "Invalid username or password"},
            )

    return render(request, "student_login.html")


def student_register_view(request):
    """
    Create a new user account and auto‑create StudentProfile.
    Template: student_register.html
    """
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm = request.POST.get("confirm_password", "")

        error = None
        if not username or not email or not password:
            error = "All fields are required."
        elif password != confirm:
            error = "Passwords do not match."
        elif User.objects.filter(username=username).exists():
            error = "Username already taken."

        if error:
            return render(
                request,
                "student_register.html",
                {
                    "error": error,
                    "username": username,
                    "email": email,
                },
            )

        # Create user and profile
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
        )
        StudentProfile.objects.get_or_create(user=user)

        # Auto‑login then go to dashboard
        login(request, user)
        return redirect("dashboard")

    return render(request, "student_register.html")


# ----------------------
# DASHBOARD & PROFILE
# ----------------------

@login_required
def dashboard_view(request):
    """
    Simple dashboard showing basic profile info.
    Template: dashboard.html
    """
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    context = {
        "profile": profile,
        "user": request.user,
    }
    return render(request, "dashboard.html", context)


@login_required
def student_profile_view(request):
    """
    View + edit student profile.
    Template: student_profile.html
    """
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        profile.full_name = request.POST.get("full_name", "").strip()
        profile.major = request.POST.get("major", "").strip()
        profile.gpa = request.POST.get("gpa", "").strip()
        profile.email = request.POST.get("email", "").strip()
        profile.phone = request.POST.get("phone", "").strip()
        profile.city = request.POST.get("city", "").strip()
        profile.about = request.POST.get("about", "").strip()
        profile.skills_text = request.POST.get("skills_text", "").strip()
        profile.save()
        return redirect("student_profile")

    return render(
        request,
        "student_profile.html",
        {
            "profile": profile,
            "user": request.user,
        },
    )


# ----------------------
# INTERNSHIP PROFILING
# ----------------------

@login_required
def internship_profile_view(request):
    """
    Show all internships with their required skills.
    Template: internship_profiling.html
    """
    internships = Internship.objects.all()
    return render(
        request,
        "internship_profiling.html",
        {"internships": internships},
    )


# ----------------------
# SKILL GAP ANALYSIS
# ----------------------

@login_required
def skill_gap_view(request):
    internships = Internship.objects.all()
    selected_internship = None
    missing_skills = []
    student_skills_list = []

    profile, _ = StudentProfile.objects.get_or_create(user=request.user)

    if getattr(profile, "skills_text", ""):
        student_skills_list = [
            s.strip().lower()
            for s in profile.skills_text.split(",")
            if s.strip()
        ]
    student_skills = set(student_skills_list)

    internship_id = request.GET.get("internship_id")
    if internship_id:
        try:
            selected_internship = Internship.objects.get(id=internship_id)
        except Internship.DoesNotExist:
            selected_internship = None

    if selected_internship:
        required = set(
            s.strip().lower()
            for s in selected_internship.required_skills.values_list("name", flat=True)
            if s.strip()
        )
        missing_skills = sorted(required - student_skills)

    return render(
        request,
        "skill_gap.html",
        {
            "internships": internships,
            "selected_internship": selected_internship,
            "missing_skills": missing_skills,
            "profile": profile,
            "student_skills": sorted(student_skills),
        },
    )



# ----------------------
# CHATBOT UI
# ----------------------

@login_required
def chatbot_ui_view(request):
    profile, _ = StudentProfile.objects.get_or_create(user=request.user)
    return render(request, "chatbot.html", {"profile": profile})


@csrf_exempt
@require_POST
@login_required
def chatbot_api_view(request):
    data = json.loads(request.body.decode("utf-8"))
    user_message = data.get("message", "")

    if not user_message.strip():
        return JsonResponse({"reply": "Please type a question about internships or skills."})

    system_prompt = (
        "You are an AI assistant helping engineering students with internships, "
        "skills, and career planning. Give clear, short, practical answers."
    )

    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message},
            ],
            max_tokens=250,
        )
        reply_text = completion.choices[0].message.content.strip()
    except Exception as e:
        # For debugging: print(e) in console, but send generic message to UI
        print("OpenAI error:", e)
        reply_text = "Sorry, I could not reach the AI service right now. Please try again later."

    return JsonResponse({"reply": reply_text})


    