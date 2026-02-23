"""
URL configuration for Parking project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Parking_app import views

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from Parking_app import views as parking_views

urlpatterns = [
    # path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
        #path('password-reset/', 
         #auth_views.PasswordResetView.as_view(template_name='password_reset.html'), 
        #name='password_reset'),
       # path('password-reset/done/', 
        # auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), 
         #name='password_reset_done'),*/
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    # path('admindb/', views.admin_dashboard, name='admindb'), 
    path('parking_booking/', views.parking_booking, name='parking_booking'),
    path('cancellation/', views.cancellation, name='cancellation'),
    path('view_user_data/', views.view_user_data, name='view_user_data'),
    path('feedback/', views.feedback, name='feedback'),
    path('login/', views.login_view, name='login'),
    path('password-reset/', views.send_otp_view, name='password_reset'),
    path('verify-otp/', views.verify_otp_view, name='verify_otp'),
    path('set-new-password/', views.set_new_password_view, name='set_new_password'),
    path('password-reset-success/', views.password_reset_success_view, name='password_reset_success'),
    # path('faq/', views.faq, name='faq'),
    path('user_dashboard/', views.user_dashboard, name='user_dashboard'),
    # path('profile/', views.profile_view, name='profile'),
    path('booking/', views.booking, name='booking'),
    path('update-profile/', views.update_profile, name='update_profile'),



     # Customer URLs
    path('dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('find-parking/', views.find_parking, name='find_parking'),
    path('get-available-spaces/', views.get_available_spaces, name='get_available_spaces'),
    path('profile/', views.profile, name='profile'),

    path('book-space/', views.book_space, name='book_space'),
    path('booking-confirmation/<int:booking_id>/', views.booking_confirmation, name='booking_confirmation'),
    path('confirm-booking/<int:booking_id>/', views.confirm_booking, name='confirm_booking'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    # path('api/bookings/<int:booking_id>/', views.booking_details_api, name='booking_details_api'),
    
    # User-facing URLs
    path('faq_view/', views.faq_view, name='faq'),
    path('submit-support-message/', views.submit_support_message, name='submit_support_message'),
    
    # Dashboard URLs
    path('support/', views.support_dashboard, name='support_dashboard'),
    path('support/<int:message_id>/', views.support_detail, name='support_detail'),
    
    # Admin URLs
    path('admindb/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/parking-lots/', views.manage_parking_lots, name='manage_parking_lots'),
    path('admin/parking-lots/add/', views.add_parking_lot, name='add_parking_lot'),
    path('admin/parking-lots/edit/<int:lot_id>/', views.edit_parking_lot, name='edit_parking_lot'),
    path('admin/spaces/<int:lot_id>/', views.manage_spaces, name='manage_spaces'),
    path('admin/spaces/add/<int:lot_id>/', views.add_space, name='add_space'),
    path('admin/spaces/edit/<int:space_id>/', views.edit_space, name='edit_space'),
    path('admin/settings/', views.admin_settings, name='admin_settings'),
    path('admin/toggle-space/<int:space_id>/', views.toggle_space_status, name='toggle_space_status'),

     path('admin/', admin.site.urls),
    # path('', include('parking_app.urls')),
    path('login/', auth_views.LoginView.as_view(template_name='parking/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('register/', parking_app_views.register, name='register'),
    path('password-change/', auth_views.PasswordChangeView.as_view(template_name='parking/password_change.html'), name='password_change'),
    path('password-change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='parking/password_change_done.html'), name='password_change_done'),

    path('admin/', admin.site.urls),  # Django admin URLs
    path('bookings/cancel/<int:booking_id>/', views.cancel_booking_admin, name='cancel_booking_admin'),


    path('payment-handler/', views.payment_handler, name='payment_handler'),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)




