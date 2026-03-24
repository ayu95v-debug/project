from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Contact, Product,Cart ,Order # ✅ Product add kiya

# Login page
def user_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'login.html')

# Signup/Register page
def user_register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        
        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})
        
        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})
        
        if User.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': 'Email already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        
        login(request, user)
        return redirect('home')
    
    return render(request, 'register.html')

# Logout
def user_logout(request):
    logout(request)
    return redirect('home')

# Home page
def index(request):
    products = Product.objects.all()   # ✅ products fetch
    return render(request, 'index.html', {'products': products})

# About page
def about(request):
    return render(request, 'about.html')

# Contact page
def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        msg = request.POST.get("msg")   # ✅ FIX (pehle galat tha)

        c = Contact(name=name, email=email, phone=phone, msg=msg)
        c.save()

    data = Contact.objects.all()
    return render(request, 'contact.html', {'data': data})

# Pricing page
def pricing(request):
    products = Product.objects.all()
    return render(request, 'pricing.html', {'products': products})

# Product Details    
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})


#Add to cart
def add_to_cart(request, id):
    product = get_object_or_404(Product, id=id)

    cart_item, created = Cart.objects.get_or_create(product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')   


def cart(request):
    items = Cart.objects.all()

    total = 0
    for item in items:
        total += item.product.price * item.quantity

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })



def checkout(request):
    items = Cart.objects.all()

    total = 0
    for item in items:
        total += item.product.price * item.quantity

    if request.method == "POST":
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        # 🔥 order save
        Order.objects.create(
            name=name,
            address=address,
            phone=phone,
            total=total
        )

        Cart.objects.all().delete()

        return redirect('success')

    return render(request, 'checkout.html', {
        'items': items,
        'total': total
    })

def remove_from_cart(request, id):
    item = Cart.objects.get(id=id)
    item.delete()
    return redirect('cart')


def increase_quantity(request, id):
    item = Cart.objects.get(id=id)
    item.quantity += 1
    item.save()
    return redirect('cart')


def decrease_quantity(request, id):
    item = Cart.objects.get(id=id)
    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()
    return redirect('cart')

def success(request):
    return render(request, 'success.html')


@login_required(login_url='login')
def my_orders(request):
    orders = Order.objects.all()
    return render(request, 'my_orders.html', {
        'orders': orders
    })