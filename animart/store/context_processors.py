from .models import Cart


def cart_count(request):
    """Injects cart item count into every template context."""
    count = 0
    if request.user.is_authenticated:
        try:
            cart = Cart.objects.get(user=request.user)
            count = cart.total_items
        except Cart.DoesNotExist:
            pass
    return {'cart_item_count': count}
