from django.urls import path
from .views import generate_questions_api
from . import views

urlpatterns = [
    path('generate-questions/', views.generate_questions_api),
    path('submit-answers/', views.submit_answers_api),
    path('generate-prompt/', views.generate_prompt_api),]

from django.urls import path
from .views import generate_questions_api

urlpatterns = [
    path('generate-questions/', generate_questions_api),
]