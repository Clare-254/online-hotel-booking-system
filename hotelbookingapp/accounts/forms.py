from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.utils import timezone
from .models import CustomUser, Hotel, Room, Booking, Review

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    phone = forms.CharField(max_length=20, required=False)
    
    class Meta:
        model = CustomUser
        fields = ("username", "email", "first_name", "last_name", "phone", "password1", "password2")
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.phone = self.cleaned_data["phone"]
        if commit:
            user.save()
        return user

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'address', 'profile_picture']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
            'address': forms.Textarea(attrs={'rows': 3}),
        }

class HotelForm(forms.ModelForm):
    class Meta:
        model = Hotel
        fields = ['name', 'display_name', 'description', 'location', 'city', 'country', 
                  'contact_email', 'contact_phone', 'website', 'star_rating', 'main_image',
                  'amenities', 'check_in_time', 'check_out_time', 'cancellation_policy', 'is_active']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'display_name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'contact_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'contact_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'website': forms.URLInput(attrs={'class': 'form-control'}),
            'star_rating': forms.NumberInput(attrs={'class': 'form-control'}),
            'main_image': forms.FileInput(attrs={'class': 'form-control'}),
            'amenities': forms.Textarea(attrs={'rows': 3, 'class': 'form-control', 'placeholder': 'Enter amenities separated by commas'}),
            'check_in_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'check_out_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'cancellation_policy': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean_amenities(self):
        amenities = self.cleaned_data.get('amenities')
        if isinstance(amenities, str):
            # Convert comma-separated string to list
            return [item.strip() for item in amenities.split(',') if item.strip()]
        return amenities
    
    def clean_main_image(self):
        main_image = self.cleaned_data.get('main_image')
        if main_image:
            # Check file extension
            valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']
            file_extension = main_image.name.lower().split('.')[-1]
            if f'.{file_extension}' not in valid_extensions:
                raise forms.ValidationError(
                    f'Invalid file format. Please upload an image file (JPG, JPEG, PNG, GIF, BMP, or WEBP).'
                )
            
            # Check file size (max 5MB)
            if main_image.size > 5 * 1024 * 1024:
                raise forms.ValidationError('Image file size must be less than 5MB.')
        
        return main_image

class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['room_number', 'room_type', 'price_per_night', 'capacity', 'size_sqm',
                  'bed_type', 'description', 'amenities', 'images', 'is_available']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'amenities': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter amenities separated by commas'}),
            'images': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Enter image URLs separated by commas'}),
        }
    
    def clean_amenities(self):
        amenities = self.cleaned_data.get('amenities')
        if isinstance(amenities, str):
            return [item.strip() for item in amenities.split(',') if item.strip()]
        return amenities
    
    def clean_images(self):
        images = self.cleaned_data.get('images')
        if isinstance(images, str):
            return [item.strip() for item in images.split(',') if item.strip()]
        return images

class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['check_in', 'check_out', 'num_guests', 'special_requests']
        widgets = {
            'check_in': forms.DateInput(attrs={'type': 'date'}),
            'check_out': forms.DateInput(attrs={'type': 'date'}),
            'special_requests': forms.Textarea(attrs={'rows': 3}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set minimum date to today
        self.fields['check_in'].widget.attrs.update({'min': timezone.now().date()})
    
    def clean(self):
        cleaned_data = super().clean()
        check_in = cleaned_data.get('check_in')
        check_out = cleaned_data.get('check_out')
        
        if check_in and check_out:
            if check_in >= check_out:
                raise forms.ValidationError('Check-out date must be after check-in date.')
            
            if check_in < timezone.now().date():
                raise forms.ValidationError('Check-in date cannot be in the past.')
        
        return cleaned_data
    
    @property
    def num_nights(self):
        check_in = self.cleaned_data.get('check_in')
        check_out = self.cleaned_data.get('check_out')
        if check_in and check_out:
            return (check_out - check_in).days
        return 0

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'title', 'comment']
        widgets = {
            'rating': forms.Select(choices=[(i, f'{i} Stars') for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'rows': 4}),
        }

class PaymentForm(forms.Form):
    PAYMENT_METHOD_CHOICES = [
        ('credit_card', 'Credit Card'),
        ('debit_card', 'Debit Card'),
        ('mpesa', 'M-Pesa'),
        ('paypal', 'PayPal'),
    ]
    
    payment_method = forms.ChoiceField(choices=PAYMENT_METHOD_CHOICES, widget=forms.RadioSelect)
    
    # Credit/Debit Card fields
    card_number = forms.CharField(max_length=16, required=False, widget=forms.TextInput(attrs={'placeholder': '1234 5678 9012 3456'}))
    card_expiry = forms.CharField(max_length=5, required=False, widget=forms.TextInput(attrs={'placeholder': 'MM/YY'}))
    card_cvv = forms.CharField(max_length=3, required=False, widget=forms.TextInput(attrs={'placeholder': '123'}))
    card_holder_name = forms.CharField(max_length=100, required=False)
    
    # M-Pesa fields
    mpesa_phone = forms.CharField(max_length=20, required=False, widget=forms.TextInput(attrs={'placeholder': '2547XXXXXXXX'}))
    
    # PayPal fields
    paypal_email = forms.EmailField(required=False)
    
    def clean(self):
        cleaned_data = super().clean()
        payment_method = cleaned_data.get('payment_method')
        
        if payment_method in ['credit_card', 'debit_card']:
            card_number = cleaned_data.get('card_number')
            card_expiry = cleaned_data.get('card_expiry')
            card_cvv = cleaned_data.get('card_cvv')
            card_holder_name = cleaned_data.get('card_holder_name')
            
            if not all([card_number, card_expiry, card_cvv, card_holder_name]):
                raise forms.ValidationError('All card fields are required for card payments.')
        
        elif payment_method == 'mpesa':
            mpesa_phone = cleaned_data.get('mpesa_phone')
            if not mpesa_phone:
                raise forms.ValidationError('M-Pesa phone number is required.')
        
        elif payment_method == 'paypal':
            paypal_email = cleaned_data.get('paypal_email')
            if not paypal_email:
                raise forms.ValidationError('PayPal email is required.')
        
        return cleaned_data

class SearchForm(forms.Form):
    query = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Search hotels...'}))
    location = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'placeholder': 'Location'}))
    check_in = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    check_out = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    guests = forms.IntegerField(min_value=1, max_value=10, initial=1, required=False)
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Dynamically populate hotel choices from database
        from .models import Hotel
        hotels = Hotel.objects.filter(is_active=True).order_by('name')
        hotel_choices = [('', 'All Hotels')] + [(hotel.id, hotel.name) for hotel in hotels]
        self.fields['hotel'] = forms.ChoiceField(choices=hotel_choices, required=False)
