from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from . import orders
from .current_user import SESSION_KEY, get_current_user, login_required
from .models import Users
from .services import get_catalog, get_categories, get_product_details


def catalog_view(request):
    """Каталог. Поиск, фильтр и сортировка доступны только авторизованным."""
    user = get_current_user(request)
    search = request.GET.get('search', '').strip()[:100]
    category_raw = request.GET.get('category', '')
    ordering = request.GET.get('ordering', '')

    category_id = int(category_raw) if category_raw.isdigit() else None
    if user is None:
        search, category_id, ordering = '', None, ''

    context = {
        'products': get_catalog(search, category_id, ordering),
        'categories': get_categories(),
        'search': search,
        'selected_category': category_id,
        'ordering': ordering,
    }
    # htmx просит только список карточек, обычный запрос — всю страницу
    if request.headers.get('HX-Request'):
        return render(request, 'Shop/_catalog_list.html', context)
    return render(request, 'Shop/catalog.html', context)


def login_view(request):
    """Вход только по логину (пароль не нужен)."""
    if get_current_user(request) is not None:
        return redirect('catalog')

    login = ''
    if request.method == 'POST':
        login = request.POST.get('login', '').strip()
        if not login:
            messages.error(request, 'Введите логин. Поле не должно быть пустым.')
        else:
            user = Users.objects.filter(login=login).first()
            if user is None:
                messages.error(
                    request,
                    f'Пользователь с логином «{login}» не найден. '
                    'Проверьте раскладку и написание логина и попробуйте ещё раз.',
                )
            else:
                request.session.cycle_key()
                request.session[SESSION_KEY] = user.pk
                return redirect('catalog')
    return render(request, 'Shop/login.html', {'login': login})


@require_POST
def logout_view(request):
    request.session.flush()
    messages.info(request, 'Вы вышли из системы. Каталог по-прежнему доступен без входа.')
    return redirect('catalog')


@login_required
def product_detail_view(request, product_id):
    product = get_product_details(product_id)
    if product is None:
        messages.error(request, 'Такого товара нет в каталоге. Выберите товар из списка.')
        return redirect('catalog')
    in_cart = orders.get_cart(request.session)
    for variant in product['variants']:
        variant['in_cart'] = in_cart.get(str(variant['id']), 0)
    return render(request, 'Shop/product_detail.html', {'product': product})


@login_required
@require_POST
def cart_add_view(request):
    product_id = request.POST.get('product_id', '')
    try:
        orders.add_to_cart(
            request.session,
            request.POST.get('variant_id'),
            request.POST.get('quantity'),
            product_id,
        )
    except orders.OrderError as error:
        messages.error(request, str(error))
        return redirect('product_detail', product_id=product_id)
    messages.success(request, 'Позиция добавлена в заказ. Добавьте ещё товары или подтвердите заказ.')
    return redirect('cart')


@login_required
def cart_view(request):
    items = orders.get_cart_items(request.session)
    return render(request, 'Shop/cart.html', {
        'items': items,
        'total': orders.get_cart_total(items),
    })


@login_required
@require_POST
def cart_update_view(request):
    try:
        orders.update_cart(request.session, request.POST.get('variant_id'), request.POST.get('quantity'))
        messages.success(request, 'Количество обновлено.')
    except orders.OrderError as error:
        messages.error(request, str(error))
    return redirect('cart')


@login_required
@require_POST
def cart_remove_view(request):
    orders.remove_from_cart(request.session, request.POST.get('variant_id'))
    messages.info(request, 'Позиция удалена из заказа.')
    return redirect('cart')


@login_required
@require_POST
def cart_cancel_view(request):
    orders.clear_cart(request.session)
    messages.info(request, 'Вы отказались от заказа. Выбранные позиции удалены, остатки не изменились.')
    return redirect('catalog')


@login_required
@require_POST
def cart_confirm_view(request):
    try:
        order = orders.confirm_order(request.session, get_current_user(request))
    except orders.OrderError as error:
        messages.error(request, str(error))
        return redirect('cart')
    messages.success(request, f'Заказ № {order.number} от {order.orderdate} оформлен. Спасибо за покупку!')
    return redirect('catalog')
