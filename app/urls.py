from django.urls import path
from app import views

urlpatterns = [

    # ---------- PUBLIC ----------
    path('', views.landingpage, name='landingpage'),
    path('menu/', views.menu, name='menu'),
    path('rewards/', views.rewards, name='rewards'),
    path('giftcard/', views.giftcard, name='giftcard'),
    path('home/', views.home, name='home'),

    # ---------- AUTH ----------
    path('register/', views.register, name='register'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.logout_view, name='logout'),

    # ---------- DASHBOARD ----------
    path('dashboard/', views.dashboard, name='dashboard'),

    # ---------- PASSWORD RESET ----------
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('reset-password/', views.reset_password, name='reset_password'),

    # ---------- PROFILE ----------
    path('profile/', views.profile, name='profile'),
    # path('profileregister/', views.profileregister, name='profileregister'),
    # path('update-profile/', views.update_profile, name='update_profile'),
    # path('update-password/', views.update_password, name='update_password'),
    # path('profile/edit/', views.profile_edit, name='profile_edit'),
    # path('profile/delete/', views.profile_delete, name='profile_delete'),

    # ---------- PRODUCTS ----------
    path('products/', views.products, name='products'),
    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),

    # ---------- CART ----------
    path('cart/', views.cart_view, name='cart'),

    # ---------- ORDERS ----------
    path('orders/', views.orders, name='orders'),

    # ---------- ADMIN ----------
    path('manage-orders/', views.manage_orders, name='manage_orders'),
    path('view-users/', views.view_users, name='view_users'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-users/', views.admin_users, name='admin_users'),
    path('profile/delete/<str:file_type>/', views.delete_profile_file, name='delete_profile_file'),



]