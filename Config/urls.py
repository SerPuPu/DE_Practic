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
]
