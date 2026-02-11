from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import UpdateView, DetailView
from django.urls import reverse_lazy

from core.forms import (
    ProfileForm
)


class ProfieView(LoginRequiredMixin, DetailView):
    template_name = 'core/profile.html'
    form_class = ProfileForm
    success_url = reverse_lazy('profile')

    def get_object(self):
        return self.request.user

class CreateCustomer():
    pass
