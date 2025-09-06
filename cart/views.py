# from django.shortcuts import redirect, render, get_object_or_404
# from products.models import Product

# # Display cart
# def cart_detail(request):
#     cart = request.session.get('cart', {})
#     items = []
#     total = 0
#     for product_id, quantity in cart.items():
#         product = get_object_or_404(Product, id=product_id)
#         items.append({'product': product, 'quantity': quantity})
#         total += product.price * quantity
#     return render(request, 'cart/cart_detail.html', {'items': items, 'total': total})


# def add_to_cart(request, product_id):
#     cart = request.session.get('cart', {})
#     cart[str(product_id)] = cart.get(str(product_id), 0) + 1
#     request.session['cart'] = cart
#     return redirect('cart:cart_detail')


# def remove_from_cart(request, product_id):
#     cart = request.session.get('cart', {})
#     if str(product_id) in cart:
#         cart[str(product_id)] -= 1
#         if cart[str(product_id)] <= 0:
#             del cart[str(product_id)]
#     request.session['cart'] = cart
#     return redirect('cart:cart_detail')
    

from django.shortcuts import redirect, render, get_object_or_404
from django.contrib.auth.decorators import login_required
from products.models import Product
from .models import CartItem

@login_required
def cart_detail(request):
    # Fetch cart items from the database for the current user
    items = CartItem.objects.filter(user=request.user)
    total = sum(item.get_total() for item in items)
    return render(request, 'cart/cart_detail.html', {'items': items, 'total': total})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Check if the item already exists in the user's cart
    cart_item, created = CartItem.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': 1}
    )
    
    # If the item existed, increment its quantity
    if not created:
        cart_item.quantity += 1
        cart_item.save()
        
    return redirect('cart:cart_detail')

@login_required
def remove_from_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    try:
        cart_item = CartItem.objects.get(user=request.user, product=product)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    except CartItem.DoesNotExist:
        pass  # Item not in cart, do nothing
        
    return redirect('cart:cart_detail')