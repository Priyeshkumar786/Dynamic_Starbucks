from multiprocessing import context
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Sum
from django.contrib.auth.models import User
from urllib3 import request
from app.models import Profile, Product, Cart, Order
import random


# ===================== PUBLIC =====================
def landingpage(request):
    return render(request, 'landingpage.html')


def menu(request):
    return render(request, 'menu.html')


def rewards(request):
    return render(request, 'rewards.html')


def giftcard(request):
    return render(request, 'giftcard.html')


def home(request):
    return render(request, 'home.html')


# ===================== REGISTER =====================
@never_cache
def register(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        age = request.POST.get('age')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')
        photo = request.FILES.get('photo')

        if not age:
            messages.error(request, "Age is required")
            return redirect('register')

        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return redirect('register')

        user = User.objects.create_user(
            username=email,
            email=email,
            password=password
        )

        profile = user.profile
        profile.name = name
        profile.contact = contact
        profile.age = age
        profile.photo = photo
        profile.save()

        messages.success(request, "Registration successful")
        return redirect('signin')

    return render(request, 'register.html')


# ===================== AUTH =====================
@never_cache
def signin(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, "Invalid email or password")

    return render(request, 'signin.html')


@login_required
def logout_view(request):
    logout(request)
    return redirect('signin')


@login_required
def signout(request):
    logout(request)
    return redirect('signin')


# ===================== DASHBOARD =====================
@login_required
def dashboard(request):
    profile = request.user.profile

    if request.method == "POST":
        profile.name = request.POST.get('name')
        profile.photo = request.FILES.get('photo', profile.photo)
        profile.video = request.FILES.get('video', profile.video)
        profile.resume = request.FILES.get('resume', profile.resume)
        profile.save()
        messages.success(request, "Profile updated successfully")
        return redirect('dashboard')

    return render(request, 'user_dashboard.html', {
        'profile': profile
    })



# ===================== USERS =====================
@login_required
def view_users(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    return render(request, 'view_users.html', {
        'users': Profile.objects.all()
    })


# ===================== PRODUCTS =====================
@login_required
def products(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})


@login_required
def add_product(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    if request.method == "POST":
        Product.objects.create(
            name=request.POST.get('name'),
            price=request.POST.get('price'),
            image=request.FILES.get('image')
        )
        return redirect('products')

    return render(request, 'add_product.html')


@login_required
def edit_product(request, id):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    product = get_object_or_404(Product, id=id)

    if request.method == "POST":
        product.name = request.POST.get('name')
        product.price = request.POST.get('price')
        if request.FILES.get('image'):
            product.image = request.FILES.get('image')
        product.save()
        return redirect('products')

    return render(request, 'edit_product.html', {'product': product})


@login_required
def delete_product(request, id):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    get_object_or_404(Product, id=id).delete()
    return redirect('products')


# ===================== CART =====================
@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user)
    total = sum(item.subtotal() for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


@login_required
def delete_cart_item(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    return redirect('cart_view')



# ===================== ORDERS =====================
@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        messages.error(request, "Cart is empty")
        return redirect('cart_view')

    total = sum(item.subtotal() for item in cart_items)

    Order.objects.create(
        user=request.user,
        total_amount=total
    )

    cart_items.delete()
    messages.success(request, "Order placed successfully")

    return redirect('orders')


@login_required
def orders(request):
    return render(request, 'orders.html', {
        'orders': Order.objects.filter(user=request.user)
    })


@login_required
def delete_order(request, id):
    get_object_or_404(Order, id=id, user=request.user).delete()
    return redirect('orders')


@login_required
def manage_orders(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    return render(request, 'manage_orders.html', {
        'orders': Order.objects.all()
    })


# ===================== PROFILE =====================
@login_required
def profile_view(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'profile.html', {'profile': profile})


@login_required
def profile(request):
    profile = get_object_or_404(Profile, user=request.user)
    return render(request, 'profile.html', {'profile': profile})


@login_required
def edit_profile(request):
    profile = get_object_or_404(Profile, user=request.user)

    if request.method == "POST":
        profile.name = request.POST.get('name')
        profile.contact = request.POST.get('contact')
        profile.age = request.POST.get('age')

        if request.FILES.get('photo'):
            profile.photo = request.FILES.get('photo')

        profile.save()
        return redirect('profile')

    return render(request, 'edit_profile.html', {'profile': profile})


# ===================== PASSWORD =====================
@login_required
def change_password(request):
    if request.method == "POST":
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')

        if not request.user.check_password(current_password):
            messages.error(request, "Current password is incorrect")
            return redirect('change_password')

        if new_password != confirm_password:
            messages.error(request, "New passwords do not match")
            return redirect('change_password')

        request.user.set_password(new_password)
        request.user.save()
        update_session_auth_hash(request, request.user)

        messages.success(request, "Password changed successfully")
        return redirect('profile')

    return render(request, 'change_password.html')


# ===================== FORGOT PASSWORD =====================
def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get('email')

        if not User.objects.filter(username=email).exists():
            messages.error(request, "Email not registered")
            return redirect('forgot_password')

        otp = str(random.randint(100000, 999999))
        request.session['reset_otp'] = otp
        request.session['reset_email'] = email

        send_mail(
            'Password Reset OTP',
            f'Your OTP is: {otp}',
            settings.DEFAULT_FROM_EMAIL,
            [email],
        )

        return redirect('verify_otp')

    return render(request, 'forgot_password.html')


def verify_otp(request):
    if request.method == "POST":
        if request.POST.get('otp') == request.session.get('reset_otp'):
            del request.session['reset_otp']
            return redirect('reset_password')

        messages.error(request, "Invalid OTP")
    return render(request, 'verify_otp.html')


def reset_password(request):
    if request.method == "POST":
        if request.POST.get('new_password') != request.POST.get('confirm_password'):
            messages.error(request, "Passwords do not match")
            return redirect('reset_password')

        user = get_object_or_404(
            User, username=request.session.get('reset_email')
        )
        user.set_password(request.POST.get('new_password'))
        user.save()

        del request.session['reset_email']
        messages.success(request, "Password reset successful")
        return redirect('signin')

    return render(request, 'reset_password.html')


# ===================== CART =====================
@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    return redirect('dashboard')


@login_required
def update_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)

    if request.method == "POST":
        qty = int(request.POST.get('quantity'))
        if qty > 0:
            cart_item.quantity = qty
            cart_item.save()
        else:
            cart_item.delete()

    return redirect('cart_view')


@login_required
def remove_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
    cart_item.delete()
    return redirect('cart_view')


from django.views.decorators.http import require_POST


@login_required
def user_dashboard(request):
    profile = request.user.profile

    if request.method == "POST":
        profile.name = request.POST.get('name')
        profile.photo = request.FILES.get('photo', profile.photo)
        profile.video = request.FILES.get('video', profile.video)
        profile.resume = request.FILES.get('resume', profile.resume)
        profile.save()

        messages.success(request, "Profile updated successfully")
        return redirect('dashboard')

    return render(request, 'user_dashboard.html', {
        'profile': profile,
        'products': Product.objects.all()
    })


# -----------------------------------------------
# admin dashboard 

@login_required
def admin_dashboard(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    context = {
        'total_users': Profile.objects.count(),
        'total_products': Product.objects.count(),
        'total_orders': Order.objects.count(),
        'total_sales': Order.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0,
        'recent_orders': Order.objects.order_by('-created_at')[:5]
    }

    return render(request, 'admin_dashboard.html', context)


@login_required
def admin_users(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    users = Profile.objects.select_related('user')
    return render(request, 'admin_users.html', {'users': users})


@login_required
def manage_orders(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    if request.method == "POST":
        order = Order.objects.get(id=request.POST.get('order_id'))
        order.status = request.POST.get('status')
        order.save()
        return redirect('manage_orders')

    return render(request, 'manage_orders.html', {
        'orders': Order.objects.all()
    })


@login_required
def manage_orders(request):
    if request.user.profile.role != 'admin':
        return redirect('dashboard')

    if request.method == "POST":
        order = Order.objects.get(id=request.POST.get('order_id'))
        order.status = request.POST.get('status')
        order.save()
        return redirect('manage_orders')

    return render(request, 'manage_orders.html', {
        'orders': Order.objects.all()
    })


from django.core.files.storage import default_storage

@login_required
def delete_profile_file(request, file_type):
    profile = request.user.profile

    if file_type == 'photo' and profile.photo:
        profile.photo.delete(save=False)
        profile.photo = None

    elif file_type == 'video' and profile.video:
        profile.video.delete(save=False)
        profile.video = None

    elif file_type == 'resume' and profile.resume:
        profile.resume.delete(save=False)
        profile.resume = None

    profile.save()
    return redirect('dashboard')
