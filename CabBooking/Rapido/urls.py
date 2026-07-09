from django.contrib import admin
from django.urls import path
from Rapido import views

urlpatterns = [

    path('admin/', admin.site.urls),

    # Home
    path('', views.home, name='home'),
    path('home/', views.home, name='home'),

    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.loginuser, name='login'),
    path('logout/', views.logoutuser, name='logout'),

    # OTP
    path('send-otp/', views.send_otp, name='send_otp'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),

    # Customer
    path('book/', views.book_ride, name='book_ride'),
    path('my_rides/', views.my_rides, name='my_rides'),

    # Driver
    path('available_rides/', views.available_rides, name='available_rides'),
    path('accept/<int:ride_id>/', views.accept_ride, name='accept_ride'),
    path('driver_rides/', views.driver_rides, name='driver_rides'),

    # Ride Status
    path(
        'status/<int:ride_id>/<str:status>/',
        views.update_status,
        name='update_status'
    ),

]