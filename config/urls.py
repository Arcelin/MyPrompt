from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

<<<<<<< HEAD
from core import views

=======
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
def home(request):
    return HttpResponse("""
    <h2>Backend Links</h2>
    <ul>
        <li><a href="/admin/">Admin Panel</a></li>
        <li><a href="/api/generate-questions/">Generate Questions</a></li>
        <li><a href="/password-reset/">Forgot Password</a></li>
    </ul>
    """)

urlpatterns = [
    path('', home),   # homepage
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),

      # Django authentication routes
    path('', include('django.contrib.auth.urls')),

    # Forgot password system
    path('password-reset/',
         auth_views.PasswordResetView.as_view(),
         name='password_reset'),

    path('password-reset/done/',
         auth_views.PasswordResetDoneView.as_view(),
         name='password_reset_done'),

    path('reset/<uidb64>/<token>/',
         auth_views.PasswordResetConfirmView.as_view(),
         name='password_reset_confirm'),

    path('reset/done/',
         auth_views.PasswordResetCompleteView.as_view(),
         name='password_reset_complete'),
<<<<<<< HEAD
         path('submit-answers/', views.submit_answers_api),
         
=======
>>>>>>> 3b6fd875cd38764f78bd24ad4b7d02db500069e0
]
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'