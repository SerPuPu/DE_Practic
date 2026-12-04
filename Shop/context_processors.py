from .current_user import get_current_user, get_full_name


def current_user(request):
    user = get_current_user(request)
    cart = request.session.get('cart', {})
    return {
        'current_user': user,
        'current_user_name': get_full_name(user) if user else '',
        'cart_count': len(cart),
    }
