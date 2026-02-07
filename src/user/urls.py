from django.contrib.auth.views import (
    LoginView, PasswordResetView,  PasswordResetDoneView,
    PasswordResetConfirmView, PasswordResetCompleteView,
    PasswordChangeView
)
from django.urls import path
from django.urls import reverse_lazy

app_name = 'user'

urlpatterns = [
    path('login/', LoginView.as_view(
        template_name='user/login.html',
    ), name='login'),

    path(
        'forget-password/', 
        PasswordResetView.as_view(
        template_name='security/forget-password.html',
        email_template_name = 'security/passwordresetemailtemplate.html',
        success_url=reverse_lazy('user:forget-password-done'),
        extra_email_context={
            'app_name': 'user'
        },
    ), name='forget-password'),
    path(
        'forget-password-done/', 
        PasswordResetDoneView.as_view(
            template_name='security/forget-password-done.html'
        ),
        name='forget-password-done'
    ),
    path(
        'reset-password/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(
            template_name='security/reset-password-form.html',
        ), 
        name='reset-password-confirm'
    ),
    path(
        'reset-complete', 
        PasswordResetCompleteView.as_view(),
        name='reset-password-complete'),
]
