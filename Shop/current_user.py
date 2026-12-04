from functools import wraps

from django.contrib import messages
from django.shortcuts import redirect

from .models import Users

SESSION_KEY = 'user_id'


def get_current_user(request):
    if not hasattr(request, '_current_user'):
        user_id = request.session.get(SESSION_KEY)
        user = None
        if user_id:
            user = Users.objects.select_related('roleid').filter(pk=user_id).first()
        request._current_user = user
    return request._current_user


def get_full_name(user):
    parts = [user.lastname, user.firstname, user.middlename]
    return ' '.join(part for part in parts if part)


def login_required(view):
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
