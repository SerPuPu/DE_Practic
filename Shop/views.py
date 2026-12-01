from django.shortcuts import render

from .services import get_catalog


def catalog_view(request):
    """Главная страница: каталог туристического снаряжения."""
    return render(request, 'Shop/catalog.html', {'products': get_catalog()})
