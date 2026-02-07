from django.urls import path

from staff.views import (
    StaffLoginView
)

app_name = 'staff'

urlpatterns = [
    path('login/',  StaffLoginView.as_view(), name='login')
]
