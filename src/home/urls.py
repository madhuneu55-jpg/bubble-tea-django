from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [

    path('', views.index, name='home'),

    path('about/', views.about, name='about'),

    path('services/', views.services, name='services'),

    path('contact/', views.contact, name='contact'),


    # Dynamic Menu
    path('dynamic-menu/', views.menu, name='menu'),


    # Cart System
    path('cart/', views.cart, name='cart'),

    path(
        'add-to-cart/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),


    # Quantity Management
    path(
        'increase/<int:product_id>/',
        views.increase_quantity,
        name='increase_quantity'
    ),


    path(
        'decrease/<int:product_id>/',
        views.decrease_quantity,
        name='decrease_quantity'
    ),


    path(
        'remove/<int:product_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),


    # Checkout
    path(
        'checkout/',
        views.checkout,
        name='checkout'
    ),


    path(
        'order-success/',
        views.order_success,
        name='order_success'
    ),
    path(
    'register/',
    views.register,
    name='register'
),

path(
    'login/',
    auth_views.LoginView.as_view(
        template_name='login.html'
    ),
    name='login'
),

path(
    'logout/',
    auth_views.LogoutView.as_view(),
    name='logout'
),
path(
    'my-orders/',
    views.my_orders,
    name='my_orders'
),
]