from django.urls import path
from . import views

urlpatterns = [
    # Home and public views
    path('', views.home, name='home'),
    path('hotels/', views.hotel_list, name='hotel_list'),
    path('hotels/<uuid:hotel_id>/', views.hotel_detail, name='hotel_detail'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    
    # User profile
    path('profile/', views.profile, name='profile'),
    
    # Booking
    path('book/<uuid:room_id>/', views.book_room, name='book_room'),
    path('booking/<uuid:booking_id>/', views.booking_detail, name='booking_detail'),
    path('payment/<uuid:booking_id>/', views.process_payment, name='process_payment'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('cancel-booking/<uuid:booking_id>/', views.cancel_booking, name='cancel_booking'),
    
    # Reviews
    path('add-review/<uuid:hotel_id>/', views.add_review, name='add_review'),
    
    # Hotel Admin
    path('hotel-admin/', views.hotel_admin_dashboard, name='hotel_admin_dashboard'),
    path('manage-hotels/', views.manage_hotels, name='manage_hotels'),
    path('add-hotel/', views.add_hotel, name='add_hotel'),
    path('edit-hotel/<uuid:hotel_id>/', views.edit_hotel, name='edit_hotel'),
    path('manage-rooms/<uuid:hotel_id>/', views.manage_rooms, name='manage_rooms'),
    path('add-room/<uuid:hotel_id>/', views.add_room, name='add_room'),
    path('edit-room/<uuid:room_id>/', views.edit_room, name='edit_room'),
]
