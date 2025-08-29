from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm

def List_Products(request):
    products = Product.objects.all()
    return render(request, "catalogue/product_list.html", {"products": products})

def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, "catalogue/product_detail.html", {"product": product})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "catalogue/product_form.html", {'form': form})

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    cart[product_id_str] = cart.get(product_id_str, 0) + 1
    request.session['cart'] = cart
    return redirect('cart_detail')

def cart_detail(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    total = 0
    for product in products:
        quantity = cart.get(str(product.id), 0)
        cart_items.append({
            'id': product.id,
            'product': product,
            'quantity': quantity,
        })
        total += product.price * quantity
    return render(request, 'catalogue/cart_detail.html', {'cart_items': cart_items, 'total': total})

def remove_from_cart(request, item_id):
    cart = request.session.get('cart', {})
    item_id_str = str(item_id)
    if item_id_str in cart:
        del cart[item_id_str]
        request.session['cart'] = cart
    return redirect('cart_detail')