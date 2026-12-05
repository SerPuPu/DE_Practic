from .current_user import get_current_user, get_full_name, is_admin, is_staff
from .models import Users


def current_user(request):
    user = get_current_user(request)
    cart = request.session.get('cart', {})

    order_client = None
    client_id = request.session.get('order_client_id')
    if client_id and is_staff(user):
        order_client = Users.objects.filter(pk=client_id).first()

    return {
        'current_user': user,
        'current_user_name': get_full_name(user) if user else '',
        'cart_count': len(cart),
        'user_is_staff': is_staff(user),
        'user_is_admin': is_admin(user),
        'order_client_name': get_full_name(order_client) if order_client else '',
    }
