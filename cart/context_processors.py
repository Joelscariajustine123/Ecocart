# from .models import CartItem


# def cart_item_count(request):
#     cart = request.session.get('cart', {})
#     count = sum(cart.values())  # total quantity of items
#     return {'cart_item_count': count}

from .models import CartItem
from django.db.models import Sum

def cart_item_count(request):
    count = 0
    if request.user.is_authenticated:
        # Sum the quantities of all items in the user's cart
        cart_items_total = CartItem.objects.filter(user=request.user).aggregate(total_quantity=Sum('quantity'))
        count = cart_items_total['total_quantity'] or 0
    return {'cart_item_count': count}