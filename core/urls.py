from django.urls import path
from .views import generate_questions_api

urlpatterns = [
    path('generate-questions/', generate_questions_api),
]