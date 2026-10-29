from django.shortcuts import render


def home(request):
    context = {
        'name': 'Joca',
        'age': 30,
        'fruits': ['Maçã', 'Banana', 'Laranja', 'Uva'],
    }
    return render(request, 'home.html', context)
