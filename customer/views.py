from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from restaurant.models import MenuItem
from customer.models import Cart, CartItem, Order, OrderItem

@login_required
def customer_menu(request):
    items = MenuItem.objects.filter(is_available=True)
    return render(request, 'customer/menu.html', {'items': items})

@login_required
def add_to_cart(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    
    cart_item, item_created = CartItem.objects.get_or_create(cart=cart, menu_item=item)
    if not item_created:
        cart_item.quantity += 1
        cart_item.save()
        
    return redirect('customer_menu')

@login_required
def view_cart(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'customer/cart.html', {'cart': cart})

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    if not cart.items.exists():
        return redirect('customer_menu')
        
    return render(request, 'customer/checkout.html', {'cart': cart})

@login_required
def process_payment(request):
    if request.method == 'POST':
        cart = get_object_or_404(Cart, user=request.user)
        if not cart.items.exists():
            return redirect('customer_menu')
            
        # Create Order
        order = Order.objects.create(
            customer=request.user,
            total_price=cart.total_price(),
            is_paid=True, # Mock payment success
            status='Pending'
        )
        
        # Create Order Items and clear cart
        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                menu_item=cart_item.menu_item,
                quantity=cart_item.quantity,
                price=cart_item.menu_item.price
            )
            cart_item.delete()
            
        return redirect('my_orders')
    return redirect('checkout')

@login_required
def my_orders(request):
    orders = Order.objects.filter(customer=request.user).order_by('-created_at')
    return render(request, 'customer/orders.html', {'orders': orders})
