from django.urls import path
from . import views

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
    path('profileregister/', views.profileregister, name='profileregister'),
    path('update-profile/', views.update_profile, name='update_profile'),
    path('update-password/', views.update_password, name='update_password'),

    # ---------- PRODUCTS ----------
    path('products/', views.products, name='products'),
    path('add-product/', views.add_product, name='add_product'),
    path('edit-product/<int:id>/', views.edit_product, name='edit_product'),
    path('delete-product/<int:id>/', views.delete_product, name='delete_product'),

    # ---------- CART ----------
    # path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    # path('delete-cart-item/<int:id>/', views.delete_cart_item, name='delete_cart_item'),
    # path('checkout/', views.checkout, name='checkout'),

    # ---------- ORDERS ----------
    path('orders/', views.orders, name='orders'),
    # path('delete-order/<int:id>/', views.delete_order, name='delete_order'),

    # ---------- ADMIN ----------
    path('manage-orders/', views.manage_orders, name='manage_orders'),
    path('view-users/', views.view_users, name='view_users'),
    # path('manage-products/', views.manage_products, name='manage_products'),
    # path('site-settings/', views.site_settings, name='site_settings'),
    # path('sales-reports/', views.sales_reports, name='sales_reports'),                                                                                                                                                  
    # path('register-admin/', views.register_admin, name='register_admin'),
    # path('admin-signin/', views.admin_signin, name='admin_signin'),
    path('register', views.register, name='register'),
    path('profile/', views.profile, name='profile'),    
    # path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('products/', views.products, name='products'),
    path('cart/', views.cart_view, name='cart'),
    # path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    # path('update-cart/<int:cart_id>/', views.update_cart, name='update_cart'),
    # path('remove-cart/<int:cart_id>/', views.remove_cart, name='remove_cart'),
    

]

# --------------------add to cart---------------------------

