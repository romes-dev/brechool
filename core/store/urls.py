from django.urls import path

from . import views

app_name = "store"

urlpatterns = [
    path("", views.home, name="home"),
    path("produtos/", views.product_list, name="product_list"),
    path("categorias/", views.category_list, name="category_list"),
    path("categorias/<slug:slug>/", views.category_detail, name="category_detail"),
    path("produto/<int:pk>/", views.product_detail, name="product_detail"),
    path("carrinho/", views.cart_view, name="cart"),
    path("carrinho/adicionar/<int:pk>/", views.add_to_cart, name="add_to_cart"),
    path("carrinho/remover/<int:pk>/", views.remove_from_cart, name="remove_from_cart"),
]
