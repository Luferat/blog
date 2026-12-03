# blog\urls.py

from django.urls import path
from . import views

# Rotas
urlpatterns = [
    path('', views.home, name='home'),                                 # Página inicial
    path('contacts/', views.contacts, name='contacts'),                # Página de contatos
    path('post/<int:id>/', views.post_detail, name='post_detail'),     # Página do post completo
    path('login/', views.login_view, name='login'),                    # Login do usuário
    path('register/', views.register, name='register'),                # Cadastro do usuário
    path('profile/', views.profile, name='profile'),                   # Perfil do usuário logado
    path('profile/edit/', views.edit_profile, name='edit_profile'),    # Editar perfil do usuário logado
    path(                                                              # Trocar a senha do usuário logado
        'profile/password/',
        views.PasswordChangeView.as_view(),
        name='password_change'
    ),
    path('search/', views.search, name='search'),                      # Página de pesquisa
]
