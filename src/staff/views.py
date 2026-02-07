from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied

class StaffLoginView(LoginView):
    template_name = 'staff/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        user = form.get_user()

        if not user.is_staff:
            # Stop login
            raise PermissionDenied("Staff access only")

        return super().form_valid(form)