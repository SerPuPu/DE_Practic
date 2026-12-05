"""Текущий пользователь: вход только по логину, без пароля (данные хранятся в сессии)."""
from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

from .models import Users

SESSION_KEY = 'user_id'


def get_current_user(request):
    """Возвращает объект Users по данным сессии или None для гостя."""
    if not hasattr(request, '_current_user'):
        user_id = request.session.get(SESSION_KEY)
        user = None
        if user_id:
            user = Users.objects.select_related('roleid').filter(pk=user_id).first()
        request._current_user = user
    return request._current_user


def get_full_name(user):
    """ФИО одной строкой (отчества может не быть)."""
    parts = [user.lastname, user.firstname, user.middlename]
    return ' '.join(part for part in parts if part)


def login_required(view):
    """Пускает в представление только авторизованных пользователей."""
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if get_current_user(request) is None:
            messages.warning(
                request,
                'Эта страница доступна только после входа. Введите свой логин, чтобы продолжить.',
            )
            return redirect('login')
        return view(request, *args, **kwargs)
    return wrapper


ROLE_ADMIN = 'Администратор'
ROLE_MANAGER = 'Менеджер'


def is_admin(user):
    return user is not None and user.roleid.role == ROLE_ADMIN


def is_staff(user):
    """Менеджер или администратор: им доступна работа с заказами."""
    return user is not None and user.roleid.role in (ROLE_ADMIN, ROLE_MANAGER)


def staff_required(view):
    """Пускает только менеджера и администратора."""
    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_staff(get_current_user(request)):
            messages.error(
                request,
                'Недостаточно прав: список заказов доступен только менеджеру и администратору. '
                'Войдите под учётной записью с нужной ролью.',
            )
            return redirect('catalog')
        return view(request, *args, **kwargs)
    return wrapper


def admin_required(view):
    """Пускает только администратора."""
    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_admin(get_current_user(request)):
            messages.error(
                request,
                'Недостаточно прав: это действие доступно только администратору.',
            )
            return redirect('orders')
        return view(request, *args, **kwargs)
    return wrapper
