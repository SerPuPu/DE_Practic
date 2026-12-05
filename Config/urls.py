from django.contrib import admin
from django.urls import path
from Shop import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.catalog_view, name='catalog'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('product/<str:product_id>/', views.product_detail_view, name='product_detail'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/', views.cart_add_view, name='cart_add'),
    path('cart/update/', views.cart_update_view, name='cart_update'),
    path('cart/remove/', views.cart_remove_view, name='cart_remove'),
    path('cart/cancel/', views.cart_cancel_view, name='cart_cancel'),
    path('cart/confirm/', views.cart_confirm_view, name='cart_confirm'),
    path('orders/', views.orders_list_view, name='orders'),
    path('orders/new/', views.order_new_view, name='order_new'),
    path('orders/<int:order_id>/', views.order_detail_view, name='order_detail'),
    path('orders/<int:order_id>/delete/', views.order_delete_view, name='order_delete'),
    path('orders/<int:order_id>/date/', views.order_date_view, name='order_date'),
    path('orders/<int:order_id>/items/<int:item_id>/delete/', views.order_item_delete_view, name='order_item_delete'),
]
