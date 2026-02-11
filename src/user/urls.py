from django.views.generic import TemplateView
from django.contrib.auth.views import (
    LoginView,
)
from django.urls import path
from django.urls import reverse_lazy

app_name = 'user'

urlpatterns = [
    path('login/', LoginView.as_view(
        template_name='user/login.html',
        next_page=reverse_lazy('user:dashboard')
    ), name='login'),
    path('dashboard/', TemplateView.as_view(
        template_name='user/dashboard.html'
    ), name='dashboard')
]
