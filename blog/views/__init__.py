# blog\views\__init__.py

from .home import home
from .contacts import contacts
from .post_detail import post_detail
from .login import login_view
from .profile import profile, edit_profile

from django.contrib.auth.views import PasswordChangeView as BasePasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
class PasswordChangeView(SuccessMessageMixin, BasePasswordChangeView):
    template_name = 'password/change.html'
    success_url = reverse_lazy('profile')
    success_message = 'Sua senha foi alterada com sucesso!'