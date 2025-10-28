from .models import Category, Product


def menu_data(request):
    categories = Category.objects.order_by("name")
    cart = request.session.get("cart", {})
    cart_quantity = sum(int(item.get("quantity", 0)) for item in cart.values())
    featured_count = Product.objects.filter(is_featured=True).count()

    return {
        "menu_categories": categories,
        "cart_quantity": cart_quantity,
        "featured_count": featured_count,
    }
