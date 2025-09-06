# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from .models import CartItem, Order, OrderItem

# @login_required
# def checkout(request):
#     items = CartItem.objects.filter(user=request.user)
#     total = sum(item.get_total for item in items)

#     if not items.exists():
#         return render(request, "orders/checkout.html", {"error": "Your cart is empty!"})

#     if request.method == "POST":
#         order = Order.objects.create(user=request.user, total_amount=total)
#         for item in items:
#             OrderItem.objects.create(
#                 order=order,
#                 product=item.product,
#                 quantity=item.quantity,
#                 price=item.product.price,
#             )
#         items.delete()  # clear cart
#         return render(request, "orders/order_placed.html", {"order": order})

#     return render(request, "orders/checkout.html", {"items": items, "total": total})


# @login_required
# def place_order(request):
#     if request.method == "POST":
#         cart = request.session.get("cart", {})
#         if not cart:
#             return redirect("cart:cart_detail")

#         order = Order.objects.create(user=request.user, total_amount=0)
#         total = 0

#         for product_id, quantity in cart.items():
#             product = get_object_or_404(Product, id=product_id)
#             subtotal = product.price * quantity
#             OrderItem.objects.create(
#                 order=order,
#                 product=product,
#                 quantity=quantity,
#                 price=product.price,
#             )
#             total += subtotal

#         order.total_amount = total
#         order.save()
#         request.session["cart"] = {}
#         return render(request, "orders/order_placed.html", {"order": order})

#     return redirect("orders:checkout")



from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from cart.models import CartItem # Import from the cart app
from .models import Order, OrderItem
from products.models import Product

@login_required
def checkout(request):
    # Get the cart items for the logged-in user from the database
    cart_items = CartItem.objects.filter(user=request.user)
    
    # Calculate the total amount
    total_amount = sum(item.get_total() for item in cart_items)
    
    # If the cart is empty, show an error
    if not cart_items.exists():
        return render(request, "orders/checkout.html", {"error": "Your cart is empty!"})

    # This block handles the "PLACE ORDER" form submission
    if request.method == "POST":
        # Create a new Order instance
        order = Order.objects.create(user=request.user, total_amount=total_amount)
        
        # Move items from the cart to the order
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
            )
        
        # Clear the user's cart after the order is placed
        cart_items.delete()
        
        # Redirect to the order placed page
        return render(request, "orders/order_placed.html", {"order": order})
        
    # For a GET request, just display the checkout page
    return render(request, "orders/checkout.html", {"items": cart_items, "total": total_amount})

# The place_order view is now obsolete and should be removed from views.py and urls.py