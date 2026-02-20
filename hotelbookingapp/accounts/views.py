from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q, Avg
from django.utils import timezone
from datetime import datetime, timedelta
from .models import CustomUser, Hotel, Room, Booking, Payment, Review
from .forms import CustomUserCreationForm, UserProfileForm, HotelForm, RoomForm, BookingForm, ReviewForm, PaymentForm

def home(request):
    """Home page view"""
    featured_hotels = Hotel.objects.filter(is_active=True)[:6]
    context = {
        'featured_hotels': featured_hotels,
    }
    return render(request, 'accounts/home.html', context)

def hotel_list(request):
    """List all hotels with search functionality"""
    hotels = Hotel.objects.filter(is_active=True)
    
    # Search functionality
    query = request.GET.get('q')
    location = request.GET.get('location')
    hotel_id = request.GET.get('hotel')
    
    if query:
        hotels = hotels.filter(
            Q(name__icontains=query) | 
            Q(display_name__icontains=query) |
            Q(description__icontains=query)
        )
    
    if location:
        hotels = hotels.filter(location__icontains=location)
    
    if hotel_id:
        hotels = hotels.filter(id=hotel_id)
    
    context = {
        'hotels': hotels,
        'query': query,
        'location': location,
        'hotel_id': hotel_id,
    }
    return render(request, 'accounts/hotel_list.html', context)

def hotel_detail(request, hotel_id):
    """Hotel detail page with rooms"""
    hotel = get_object_or_404(Hotel, id=hotel_id, is_active=True)
    rooms = hotel.rooms.filter(is_available=True)
    
    # Get check-in and check-out dates from request
    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    
    if check_in and check_out:
        try:
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
            
            # Filter rooms that are available for the selected dates
            available_rooms = []
            for room in rooms:
                if room.is_available_for_dates(check_in_date, check_out_date):
                    available_rooms.append(room)
            rooms = available_rooms
        except ValueError:
            pass
    
    # Get reviews
    reviews = hotel.reviews.all().order_by('-created_at')[:10]
    
    context = {
        'hotel': hotel,
        'rooms': rooms,
        'reviews': reviews,
        'check_in': check_in,
        'check_out': check_out,
    }
    return render(request, 'accounts/hotel_detail.html', context)

@login_required
def book_room(request, room_id):
    """Book a room"""
    room = get_object_or_404(Room, id=room_id, is_available=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.room = room
            booking.total_amount = booking.num_nights * room.price_per_night
            
            # Check if room is still available
            if not room.is_available_for_dates(booking.check_in, booking.check_out):
                messages.error(request, 'This room is not available for the selected dates.')
                return render(request, 'accounts/book_room.html', {'form': form, 'room': room})
            
            booking.save()
            messages.success(request, f'Booking {booking.booking_id} created successfully!')
            return redirect('process_payment', booking_id=booking.id)
    else:
        initial_data = {
            'check_in': request.GET.get('check_in'),
            'check_out': request.GET.get('check_out'),
            'num_guests': request.GET.get('num_guests', 1),
        }
        form = BookingForm(initial=initial_data)
    
    context = {
        'form': form,
        'room': room,
    }
    return render(request, 'accounts/book_room.html', context)

@login_required
def booking_detail(request, booking_id):
    """View booking details"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    context = {
        'booking': booking,
    }
    return render(request, 'accounts/booking_detail.html', context)

@login_required
def my_bookings(request):
    """View user's bookings"""
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'bookings': bookings,
    }
    return render(request, 'accounts/my_bookings.html', context)

@login_required
def cancel_booking(request, booking_id):
    """Cancel a booking"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    if booking.status in ['confirmed', 'pending']:
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully.')
    else:
        messages.error(request, 'This booking cannot be cancelled.')
    
    return redirect('my_bookings')

def register(request):
    """User registration"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'accounts/register.html', {'form': form})

def user_login(request):
    """User login"""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f'You are now logged in as {username}.')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'accounts/login.html', {'form': form})

@login_required
def user_logout(request):
    """User logout"""
    logout(request)
    messages.info(request, 'You have successfully logged out.')
    return redirect('home')

@login_required
def profile(request):
    """User profile"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    # Calculate statistics
    total_bookings = request.user.bookings.count()
    hotels_visited = request.user.bookings.values('room__hotel').distinct().count()
    confirmed_bookings = request.user.bookings.filter(status='confirmed').count()
    pending_bookings = request.user.bookings.filter(status='pending').count()
    
    context = {
        'form': form,
        'total_bookings': total_bookings,
        'hotels_visited': hotels_visited,
        'confirmed_bookings': confirmed_bookings,
        'pending_bookings': pending_bookings,
    }
    return render(request, 'accounts/profile.html', context)

@login_required
def add_review(request, hotel_id):
    """Add a review for a hotel"""
    hotel = get_object_or_404(Hotel, id=hotel_id)
    
    # Check if user has stayed at this hotel
    user_bookings = Booking.objects.filter(
        user=request.user,
        room__hotel=hotel,
        status='completed'
    )
    
    if not user_bookings.exists():
        messages.error(request, 'You can only review hotels where you have stayed.')
        return redirect('hotel_detail', hotel_id=hotel_id)
    
    # Check if user has already reviewed
    if Review.objects.filter(user=request.user, hotel=hotel).exists():
        messages.error(request, 'You have already reviewed this hotel.')
        return redirect('hotel_detail', hotel_id=hotel_id)
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.hotel = hotel
            review.booking = user_bookings.first()  # Link to first completed booking
            review.is_verified = True
            review.save()
            messages.success(request, 'Review added successfully!')
            return redirect('hotel_detail', hotel_id=hotel_id)
    else:
        form = ReviewForm()
    
    context = {
        'form': form,
        'hotel': hotel,
    }
    return render(request, 'accounts/add_review.html', context)

# Hotel Admin Views
@login_required
def hotel_admin_dashboard(request):
    """Dashboard for hotel administrators"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    # Get hotels managed by this user (if hotel_admin)
    if request.user.role == 'hotel_admin':
        hotels = Hotel.objects.filter(is_active=True)
    else:  # system_admin
        hotels = Hotel.objects.all()
    
    # Get recent bookings
    recent_bookings = Booking.objects.filter(
        room__hotel__in=hotels
    ).order_by('-created_at')[:10]
    
    context = {
        'hotels': hotels,
        'recent_bookings': recent_bookings,
    }
    return render(request, 'accounts/hotel_admin_dashboard.html', context)

@login_required
def manage_hotels(request):
    """Manage hotels for hotel admin"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    hotels = Hotel.objects.all()
    context = {
        'hotels': hotels,
    }
    return render(request, 'accounts/manage_hotels.html', context)

@login_required
def add_hotel(request):
    """Add a new hotel"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    if request.method == 'POST':
        form = HotelForm(request.POST, request.FILES)
        if form.is_valid():
            hotel = form.save()
            messages.success(request, f'Hotel {hotel.display_name} added successfully!')
            return redirect('manage_hotels')
    else:
        form = HotelForm()
    
    context = {
        'form': form,
    }
    return render(request, 'accounts/add_hotel.html', context)

@login_required
def edit_hotel(request, hotel_id):
    """Edit an existing hotel"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    hotel = get_object_or_404(Hotel, id=hotel_id)
    
    if request.method == 'POST':
        form = HotelForm(request.POST, request.FILES, instance=hotel)
        if form.is_valid():
            hotel = form.save()
            messages.success(request, f'Hotel {hotel.display_name} updated successfully!')
            return redirect('manage_hotels')
    else:
        form = HotelForm(instance=hotel)
    
    context = {
        'form': form,
        'hotel': hotel,
    }
    return render(request, 'accounts/edit_hotel.html', context)

@login_required
def manage_rooms(request, hotel_id):
    """Manage rooms for a hotel"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    hotel = get_object_or_404(Hotel, id=hotel_id)
    rooms = hotel.rooms.all()
    
    context = {
        'hotel': hotel,
        'rooms': rooms,
    }
    return render(request, 'accounts/manage_rooms.html', context)

@login_required
def add_room(request, hotel_id):
    """Add a new room to a hotel"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    hotel = get_object_or_404(Hotel, id=hotel_id)
    
    if request.method == 'POST':
        form = RoomForm(request.POST, request.FILES)
        if form.is_valid():
            room = form.save(commit=False)
            room.hotel = hotel
            room.save()
            messages.success(request, f'Room {room.room_number} added successfully!')
            return redirect('manage_rooms', hotel_id=hotel_id)
    else:
        form = RoomForm()
    
    context = {
        'form': form,
        'hotel': hotel,
    }
    return render(request, 'accounts/add_room.html', context)

@login_required
def edit_room(request, room_id):
    """Edit an existing room"""
    if request.user.role not in ['hotel_admin', 'system_admin']:
        messages.error(request, 'You do not have permission to access this page.')
        return redirect('home')
    
    room = get_object_or_404(Room, id=room_id)
    
    if request.method == 'POST':
        form = RoomForm(request.POST, request.FILES, instance=room)
        if form.is_valid():
            room = form.save()
            messages.success(request, f'Room {room.room_number} updated successfully!')
            return redirect('manage_rooms', hotel_id=room.hotel.id)
    else:
        form = RoomForm(instance=room)
    
    context = {
        'form': form,
        'room': room,
        'hotel': room.hotel,
    }
    return render(request, 'accounts/edit_room.html', context)

@login_required
def process_payment(request, booking_id):
    """Process payment for a booking"""
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    
    # Check if payment already exists
    if hasattr(booking, 'payment'):
        messages.error(request, 'Payment has already been processed for this booking.')
        return redirect('booking_detail', booking_id=booking_id)
    
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            # Create payment record
            payment = Payment.objects.create(
                booking=booking,
                amount=booking.total_amount,
                payment_method=form.cleaned_data['payment_method'],
                transaction_id=f"TXN{datetime.now().strftime('%Y%m%d%H%M%S')}",
                payment_date=timezone.now(),
                status='completed'  # In real implementation, this would be 'pending' initially
            )
            
            # Update booking status
            booking.status = 'confirmed'
            booking.save()
            
            messages.success(request, f'Payment of KES {booking.total_amount} processed successfully!')
            return redirect('booking_detail', booking_id=booking_id)
    else:
        form = PaymentForm()
    
    context = {
        'form': form,
        'booking': booking,
    }
    return render(request, 'accounts/payment.html', context)
