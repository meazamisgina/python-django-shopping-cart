from django.urls import path
from .views import List_Products,product_detail,create_product, add_to_cart, cart_detail, remove_from_cart

urlpatterns=[
    path("products/", List_Products, name="product_list"),
    path("products/<int:id>", product_detail, name="product_detail"),
    path('products/create/', create_product, name='product_create'), 
    path("products/<int:product_id>/add/", add_to_cart, name="add_to_cart"),
    path("cart/", cart_detail, name="cart_detail"),
    path("cart/remove/<int:item_id>/", remove_from_cart, name="remove_from_cart"),

]

