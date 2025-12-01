from django.urls import path
from .views import internship_profile_view
from .views import internship_apply_view


urlpatterns = [
   path('profiling/', internship_profile_view, name='internship_profiling'),
    path('apply/<int:pk>/', internship_apply_view, name='internship_apply'),

]
