from decimal import Decimal

from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Category, Product


def _get_cart(session):
    cart = session.get("cart", {})
    if "cart" not in session:
        session["cart"] = cart
    return cart


def _save_cart(session, cart):
    session["cart"] = cart
    session.modified = True


def home(request):
    featured_products = (
        Product.objects.filter(is_featured=True)
        .select_related("category")
        .order_by("name")[:8]
    )
    latest_products = (
        Product.objects.select_related("category")
        .order_by("-created_at")
        .all()[:12]
    )
    categories = (
        Category.objects.annotate(product_count=Count("products"))
        .prefetch_related("products")
        .order_by("name")
    )

    context = {
        "page_title": "Início",
        "featured_products": featured_products,
        "latest_products": latest_products,
        "highlight_categories": categories[:6],
    }
    return render(request, "store/home.html", context)


def product_list(request):
    products = (
        Product.objects.select_related("category").order_by("category__name", "name")
    )
    context = {
        "page_title": "Produtos",
        "products": products,
    }
    return render(request, "store/product_list.html", context)


def category_list(request):
    categories = (
        Category.objects.annotate(product_count=Count("products"))
        .prefetch_related("products")
        .order_by("name")
    )
    context = {
        "page_title": "Categorias",
        "categories": categories,
    }
    return render(request, "store/category_list.html", context)


def category_detail(request, slug):
    category = get_object_or_404(
        Category.objects.prefetch_related("products"), slug=slug
    )
    products = category.products.select_related("category").order_by("name")
    context = {
        "page_title": f"Categoria: {category.name}",
        "category": category,
        "products": products,
    }
    return render(request, "store/category_detail.html", context)


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.select_related("category"), pk=pk)
    context = {
        "page_title": product.name,
        "product": product,
    }
    return render(request, "store/product_detail.html", context)


def cart_view(request):
    cart = _get_cart(request.session)
    product_ids = [int(product_id) for product_id in cart.keys()]
    products = Product.objects.filter(pk__in=product_ids).select_related("category")
    products_map = {product.pk: product for product in products}

    items = []
    total = Decimal("0.00")

    for product_id_str, item_data in cart.items():
        product_id = int(product_id_str)
        product = products_map.get(product_id)
        if not product:
            continue

        quantity = int(item_data.get("quantity", 1))
        subtotal = product.price * quantity
        total += subtotal

        items.append(
            {
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal,
            }
        )

    context = {
        "page_title": "Carrinho",
        "cart_items": items,
        "cart_total": total,
    }
    return render(request, "store/cart.html", context)


@require_POST
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    try:
        quantity = int(request.POST.get("quantity", 1))
    except (TypeError, ValueError):
        quantity = 1
    quantity = max(quantity, 1)

    cart = _get_cart(request.session)
    product_key = str(product.pk)

    if product_key in cart:
        cart[product_key]["quantity"] += quantity
    else:
        cart[product_key] = {"quantity": quantity}

    _save_cart(request.session, cart)
    redirect_to = request.POST.get("next") or product.get_absolute_url()
    return redirect(redirect_to)


@require_POST
def remove_from_cart(request, pk):
    cart = _get_cart(request.session)
    product_key = str(pk)

    if product_key in cart:
        cart.pop(product_key)
        _save_cart(request.session, cart)

    redirect_to = request.POST.get("next")
    if redirect_to:
        return redirect(redirect_to)
    return redirect("store:cart")
