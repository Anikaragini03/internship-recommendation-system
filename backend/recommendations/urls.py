from django.http import JsonResponse
from django.urls import path
from .views import ChatbotAPIView, chatbot_ui  # chatbot_ui is optional (for HTML page)

# Option 1: For JSON root message only, keep this function:
def recommendations_root(request):
    return JsonResponse({"detail": "Try /api/recommendations/chatbot/."})

urlpatterns = [
    path('', recommendations_root),          # Root guidance message (JSON)
    path('chatbot/', ChatbotAPIView.as_view(), name='chatbot'),            # Chatbot API
    # Optionally: path('ui/', chatbot_ui, name='chatbot-ui'),     # HTML UI version (if made)
]
from .views import ChatbotAPIView, chatbot_ui,SkillGapAPIView
from django.urls import path

urlpatterns = [
    path('ui/', chatbot_ui, name='chatbot-ui'),           # UI page (animated chat)
    path('chatbot/', ChatbotAPIView.as_view(), name='chatbot'),
      path('skill-gap/', SkillGapAPIView.as_view(), name='skill-gap'),
]
from .views import skill_gap_view

urlpatterns += [
    path('skill-gap-ui/', skill_gap_view, name='skill-gap-ui')
]



from .views import student_login  # Make sure this import is present!

urlpatterns += [
    path('login/', student_login, name='student-login'),
]


