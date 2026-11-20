# blog\urls.py

from django.urls import path
from . import views
from django.contrib.auth.views import PasswordChangeView
from django.urls import reverse_lazy

# Rotas
urlpatterns = [
    path('', views.home, name='home'),                                 # Página inicial
    path('contacts/', views.contacts, name='contacts'),                # Página de contatos
    path('post/<int:id>/', views.post_detail, name='post_detail'),     # Página do post completo
    path('login/', views.login_view, name='login'),                    # Login do usuário
    path('profile/', views.profile, name='profile'),                   # Perfil do usuário logado
    path('profile/edit/', views.edit_profile, name='edit_profile'),    # Editar perfil do usuário logado
    path(                                                              # Editar a senha do usuário logado
        'profile/password/',
        PasswordChangeView.as_view(
            template_name='password_change.html',
            success_url=reverse_lazy('profile')
        ),
        name='password_change'
    ),
]
