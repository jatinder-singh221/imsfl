from django.urls import path
from django.views.generic import TemplateView

from staff.views import (
    StaffLoginView
)

app_name = 'staff'

urlpatterns = [
    path('login/',  StaffLoginView.as_view(), name='login'),
    path('home', TemplateView.as_view(template_name='staff/home.html'), name='home')
]
