from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.http import JsonResponse
from .models import Product, Category, Cart, CartItem, Order, OrderItem
from .forms import RegisterForm, LoginForm, CheckoutForm
import json


# ─── HOME ────────────────────────────────────────────────────────────────────
def home(request):
    featured_products = Product.objects.filter(is_featured=True, stock__gt=0)[:8]
    new_arrivals = Product.objects.filter(is_new=True, stock__gt=0)[:4]
    categories = Category.objects.all()
    context = {
        'featured_products': featured_products,
        'new_arrivals': new_arrivals,
        'categories': categories,
    }
    return render(request, 'store/home.html', context)


# ─── PRODUCT LIST ────────────────────────────────────────────────────────────
def product_list(request):
    products = Product.objects.filter(stock__gt=0)
    categories = Category.objects.all()

    # Search
    query = request.GET.get('q', '')
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__name__icontains=query)
        )

    # Filter by category
    category_slug = request.GET.get('category', '')
    if category_slug:
        products = products.filter(category__slug=category_slug)

    # Filter by price range
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Sort
    sort = request.GET.get('sort', 'newest')
    sort_map = {
        'newest':     '-created_at',
        'oldest':     'created_at',
        'price_asc':  'price',
        'price_desc': '-price',
        'rating':     '-rating',
        'name':       'name',
    }
    products = products.order_by(sort_map.get(sort, '-created_at'))

    context = {
        'products': products,
        'categories': categories,
        'query': query,
        'current_category': category_slug,
        'current_sort': sort,
        'min_price': min_price,
        'max_price': max_price,
        'total_count': products.count(),
    }
    return render(request, 'store/product_list.html', context)


# ─── PRODUCT DETAIL ──────────────────────────────────────────────────────────
def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug)
    related = Product.objects.filter(
        category=product.category, stock__gt=0
    ).exclude(id=product.id)[:4]
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related,
    })


# ─── CART ────────────────────────────────────────────────────────────────────
@login_required
def cart(request):
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)
    items = cart_obj.items.select_related('product').all()
    return render(request, 'store/cart.html', {'cart': cart_obj, 'items': items})


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart_obj, product=product)
    if not created:
        if item.quantity < product.stock:
            item.quantity += 1
            item.save()
            messages.success(request, f'"{product.name}" quantity updated.')
        else:
            messages.warning(request, f'Sorry, only {product.stock} in stock.')
    else:
        messages.success(request, f'"{product.name}" added to cart!')

    next_url = request.META.get('HTTP_REFERER', '/')
    return redirect(next_url)


@login_required
def update_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    action = request.POST.get('action')

    if action == 'increase':
        if item.quantity < item.product.stock:
            item.quantity += 1
            item.save()
    elif action == 'decrease':
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
            messages.info(request, 'Item removed from cart.')
    elif action == 'remove':
        item.delete()
        messages.info(request, 'Item removed from cart.')

    return redirect('cart')


@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.info(request, 'Item removed from cart.')
    return redirect('cart')


# ─── CHECKOUT ────────────────────────────────────────────────────────────────
@login_required
def checkout(request):
    cart_obj, _ = Cart.objects.get_or_create(user=request.user)
    items = cart_obj.items.select_related('product').all()

    if not items:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                total_price=cart_obj.total_price,
                shipping_name=form.cleaned_data['full_name'],
                shipping_email=form.cleaned_data['email'],
                shipping_phone=form.cleaned_data['phone'],
                shipping_address=form.cleaned_data['address'],
                shipping_city=form.cleaned_data['city'],
                shipping_state=form.cleaned_data['state'],
                shipping_zip=form.cleaned_data['zip_code'],
                payment_method=form.cleaned_data['payment_method'],
                status='processing',
            )
            # Create order items and reduce stock
            for item in items:
                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    price=item.product.price,
                    quantity=item.quantity,
                )
                item.product.stock -= item.quantity
                item.product.save()

            # Clear cart
            items.delete()

            messages.success(request, f'Order #{order.order_number} placed successfully!')
            return redirect('order_confirmation', order_number=order.order_number)
    else:
        initial = {
            'full_name': f'{request.user.first_name} {request.user.last_name}'.strip(),
            'email': request.user.email,
        }
        form = CheckoutForm(initial=initial)

    context = {'form': form, 'cart': cart_obj, 'items': items}
    return render(request, 'store/checkout.html', context)


# ─── ORDER CONFIRMATION ───────────────────────────────────────────────────────
@login_required
def order_confirmation(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, 'store/order_confirmation.html', {'order': order})


# ─── ORDER HISTORY ────────────────────────────────────────────────────────────
@login_required
def order_history(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/orders.html', {'orders': orders})


# ─── AUTH ─────────────────────────────────────────────────────────────────────
def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            messages.success(request, f'Welcome to Animart, {user.username}!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'store/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect(request.GET.get('next', 'home'))
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()

    return render(request, 'store/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')


# ─── CATEGORY ────────────────────────────────────────────────────────────────
def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    products = Product.objects.filter(category=category, stock__gt=0)
    return render(request, 'store/product_list.html', {
        'products': products,
        'categories': Category.objects.all(),
        'current_category': slug,
        'category': category,
        'total_count': products.count(),
        'query': '',
        'current_sort': 'newest',
        'min_price': '',
        'max_price': '',
    })
