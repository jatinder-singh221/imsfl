from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy


class StaffLoginView(LoginView):
    template_name = 'staff/login.html'
    redirect_authenticated_user = True
    next_page = reverse_lazy("staff:dashboard")

    def form_valid(self, form):
        user = form.get_user()

        if not user.is_staff:
            form.add_error('username', 'You do not have the necessary permission to log in.')
            return self.form_invalid(form)

        return super().form_valid(form)