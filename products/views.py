from django.shortcuts import render, HttpResponseRedirect, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from products.models import ProductCategory, Products, Basket
from django.core.paginator import Paginator
from users.models import User

# Create your views here.

def index(request):
    context = {
        'title': 'Store',
        'is_promotion': False,
    }
    return render(request, 'products/index.html', context)

def products(request, category_id=None, page_number=1): # None - переменая может быть пустым
    # if category_id:
    #     products = Products.objects.filter(category_id=category_id)
    # else:
    #     products = Products.objects.all()

    products = Products.objects.filter(category_id=category_id) if category_id else Products.objects.all() # в одну строчку,

    per_page = 6
    paginator = Paginator(products, per_page)
    products_paginator = paginator.page(page_number)

    context = {
        'title': 'Store - Каталог',
        'categories': ProductCategory.objects.all(),
        'products': products_paginator,
        }
    return render(request, 'products/products.html', context)


@login_required
def basket_add(request, product_id):
    product = Products.objects.get(id=product_id)
    baskets = Basket.objects.filter(user=request.user, product=product)

    if not baskets.exists():
        Basket.objects.create(user=request.user, product=product, quantity=1)
    else:
        basket = baskets.first()
        basket.quantity += 1
        basket.save()

    return HttpResponseRedirect(request.META['HTTP_REFERER'])


@login_required
def basket_remove(request, basket_id):
    basket = Basket.objects.get(id=basket_id)
    basket.delete()
    return HttpResponseRedirect(request.META['HTTP_REFERER'])

@login_required
def create_order(request):
    if request.method == 'POST':
        baskets = Basket.objects.filter(user=request.user)
        baskets.delete()
        messages.success(request, "Заказ оформлен!")
        return redirect('users:profile')