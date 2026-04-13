from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from restaurant.models import MenuItem
from customer.models import Order
from restaurant.forms import MenuItemForm

@login_required
def restaurant_dashboard(request):
    if not request.user.is_restaurant:
        return redirect('dashboard_redirect')
        
    items = MenuItem.objects.filter(restaurant=request.user)
    # Get all orders that include items from this restaurant. 
    # For simplicity, we just grab all orders if it's a small system,
    # but let's filter orders that have items belonging to this restaurant.
    orders = Order.objects.filter(items__menu_item__restaurant=request.user).distinct().order_by('-created_at')
    
    return render(request, 'restaurant/dashboard.html', {'items': items, 'orders': orders})

@login_required
def add_item(request):
    if not request.user.is_restaurant:
        return redirect('dashboard_redirect')
        
    if request.method == 'POST':
        form = MenuItemForm(request.POST)
        if form.is_valid():
            item = form.save(commit=False)
            item.restaurant = request.user
            item.save()
            return redirect('restaurant_dashboard')
    else:
        form = MenuItemForm()
    return render(request, 'restaurant/item_form.html', {'form': form})

@login_required
def delete_item(request, item_id):
    if not request.user.is_restaurant:
        return redirect('dashboard_redirect')
        
    item = get_object_or_404(MenuItem, id=item_id, restaurant=request.user)
    if request.method == 'POST':
        item.delete()
        return redirect('restaurant_dashboard')
    return render(request, 'restaurant/item_confirm_delete.html', {'item': item})

@login_required
def update_order_status(request, order_id):
    if not request.user.is_restaurant:
        return redirect('dashboard_redirect')
        
    if request.method == 'POST':
        order = get_object_or_404(Order, id=order_id)
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
    return redirect('restaurant_dashboard')
