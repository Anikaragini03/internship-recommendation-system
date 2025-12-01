


# Create your views here.
# backend/internships/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Internship

def internship_profile_view(request):
    internships = Internship.objects.all()
    return render(request, 'internship_profiling.html', {'internships': internships})
@login_required
def internship_apply_view(request, pk):
    internship = get_object_or_404(Internship, pk=pk)
    if request.method == 'POST':
        # Here you would normally save an application (model/Form)
        # For now just redirect back to the profiling list with a success flag.
        return redirect('/students/internships/profile/?applied=' + str(internship.id))

    return render(request, 'internship_apply.html', {
        'internship': internship,
    })