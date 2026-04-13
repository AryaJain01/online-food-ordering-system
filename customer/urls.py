from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.customer_menu, name='customer_menu'),
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/add/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('process-payment/', views.process_payment, name='process_payment'),
    path('my-orders/', views.my_orders, name='my_orders'),
]
