from django.contrib.auth.views import (
    PasswordResetView,  PasswordResetDoneView,
    PasswordResetConfirmView, PasswordResetCompleteView,
)

from django.urls import path
from django.urls import reverse_lazy

from core.views import (
    ProfieView
)

app_name = 'core'

urlpatterns = [
    path(
        'forget-password/', 
        PasswordResetView.as_view(
        template_name='core/forget-password.html',
        email_template_name = 'core/passwordresetemailtemplate.html',
        success_url=reverse_lazy('forget-password-done')
    ), name='forget-password'),
    path(
        'forget-password-done/', 
        PasswordResetDoneView.as_view(
            template_name='core/forget-password-done.html'
        ),
        name='forget-password-done'
    ),
    path(
        'reset-password/<uidb64>/<token>/',
        PasswordResetConfirmView.as_view(
            template_name='core/reset-password-form.html',
            success_url=reverse_lazy('reset-password-complete')
            
        ), 
        name='reset-password-confirm'
    ),
    path(
        'reset-complete/', 
        PasswordResetCompleteView.as_view(
            template_name='core/reset-password-done.html'
        ),
        name='reset-password-complete'),
    path(
        'profile/',
        ProfieView.as_view(),
        name='profile'
    )
]
