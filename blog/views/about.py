# blog\views\about.py

from django.shortcuts import render


def about_site(request):
    return render(
        request,
        'about/site.html',
        {'page_title': 'Sobre o Site'}
    )


def about_owner(request):
    return render(
        request,
        'about/owner.html',
        {'page_title': 'Sobre o Autor'}
    )


def privacy(request):
    return render(
        request,
        'about/privacy.html',
        {'page_title': 'Políticas de Privacidade'}
    )
