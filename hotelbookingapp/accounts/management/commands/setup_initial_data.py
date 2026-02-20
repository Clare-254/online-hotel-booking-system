from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from accounts.models import Hotel, Room
from decimal import Decimal

User = get_user_model()

class Command(BaseCommand):
    help = 'Set up initial data for the hotel booking system'

    def handle(self, *args, **options):
        self.stdout.write('Setting up initial data...')
        
        # Create system admin user
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_user(
                username='admin',
                email='admin@hotelhub.com',
                password='admin123',
                first_name='System',
                last_name='Administrator',
                role='system_admin',
                is_staff=True,
                is_superuser=True
            )
            self.stdout.write(self.style.SUCCESS('Created system admin user'))
        
        # Create hotels
        hotels_data = [
            {
                'name': 'hillton',
                'display_name': 'Hillton Hotel Nairobi',
                'description': 'Luxury hotel in the heart of Nairobi with world-class amenities and stunning city views.',
                'location': 'Nairobi Central Business District',
                'city': 'Nairobi',
                'contact_email': 'info@hillton-nairobi.com',
                'contact_phone': '+254 20 1234567',
                'website': 'https://hillton-nairobi.com',
                'star_rating': 5,
                'amenities': ['Free WiFi', 'Swimming Pool', 'Spa', 'Restaurant', 'Bar', 'Gym', 'Business Center', 'Airport Shuttle'],
                'rooms': [
                    {'room_number': '101', 'room_type': 'single', 'price': '15000.00', 'capacity': 1, 'size_sqm': 25},
                    {'room_number': '201', 'room_type': 'double', 'price': '25000.00', 'capacity': 2, 'size_sqm': 35},
                    {'room_number': '301', 'room_type': 'deluxe', 'price': '35000.00', 'capacity': 2, 'size_sqm': 45},
                    {'room_number': '401', 'room_type': 'suite', 'price': '50000.00', 'capacity': 4, 'size_sqm': 65},
                ]
            },
            {
                'name': 'savannah',
                'display_name': 'Savannah Hotel Mombasa',
                'description': 'Beachfront paradise offering breathtaking ocean views and tropical luxury.',
                'location': 'Diani Beach',
                'city': 'Mombasa',
                'contact_email': 'info@savannah-mombasa.com',
                'contact_phone': '+254 41 2345678',
                'website': 'https://savannah-mombasa.com',
                'star_rating': 4,
                'amenities': ['Beach Access', 'Free WiFi', 'Swimming Pool', 'Restaurant', 'Bar', 'Water Sports', 'Spa'],
                'rooms': [
                    {'room_number': '101', 'room_type': 'single', 'price': '12000.00', 'capacity': 1, 'size_sqm': 30},
                    {'room_number': '201', 'room_type': 'double', 'price': '20000.00', 'capacity': 2, 'size_sqm': 40},
                    {'room_number': '301', 'room_type': 'deluxe', 'price': '30000.00', 'capacity': 2, 'size_sqm': 50},
                ]
            },
            {
                'name': 'sandland',
                'display_name': 'Sandland Hotel Watamu',
                'description': 'Eco-friendly resort nestled between pristine beaches and lush forests.',
                'location': 'Watamu Beach',
                'city': 'Watamu',
                'contact_email': 'info@sandland-watamu.com',
                'contact_phone': '+254 42 3456789',
                'website': 'https://sandland-watamu.com',
                'star_rating': 4,
                'amenities': ['Beach Access', 'Free WiFi', 'Swimming Pool', 'Restaurant', 'Eco Tours', 'Diving Center'],
                'rooms': [
                    {'room_number': '101', 'room_type': 'single', 'price': '10000.00', 'capacity': 1, 'size_sqm': 28},
                    {'room_number': '201', 'room_type': 'double', 'price': '18000.00', 'capacity': 2, 'size_sqm': 38},
                    {'room_number': '301', 'room_type': 'deluxe', 'price': '28000.00', 'capacity': 2, 'size_sqm': 48},
                ]
            },
            {
                'name': 'spring',
                'display_name': 'Spring Hotel Nakuru',
                'description': 'Modern hotel near Lake Nakuru National Park, perfect for safari enthusiasts.',
                'location': 'Nakuru Town',
                'city': 'Nakuru',
                'contact_email': 'info@spring-nakuru.com',
                'contact_phone': '+254 51 4567890',
                'website': 'https://spring-nakuru.com',
                'star_rating': 3,
                'amenities': ['Free WiFi', 'Swimming Pool', 'Restaurant', 'Bar', 'Safari Tours', 'Conference Room'],
                'rooms': [
                    {'room_number': '101', 'room_type': 'single', 'price': '8000.00', 'capacity': 1, 'size_sqm': 22},
                    {'room_number': '201', 'room_type': 'double', 'price': '15000.00', 'capacity': 2, 'size_sqm': 32},
                    {'room_number': '301', 'room_type': 'deluxe', 'price': '22000.00', 'capacity': 2, 'size_sqm': 42},
                ]
            },
            {
                'name': 'greenvalley',
                'display_name': 'Greenvalley Hotel Kisumu',
                'description': 'Sustainable hotel overlooking Lake Victoria with beautiful gardens.',
                'location': 'Kisumu City Center',
                'city': 'Kisumu',
                'contact_email': 'info@greenvalley-kisumu.com',
                'contact_phone': '+254 57 5678901',
                'website': 'https://greenvalley-kisumu.com',
                'star_rating': 3,
                'amenities': ['Free WiFi', 'Swimming Pool', 'Restaurant', 'Bar', 'Garden', 'Lake View', 'Conference Facilities'],
                'rooms': [
                    {'room_number': '101', 'room_type': 'single', 'price': '7000.00', 'capacity': 1, 'size_sqm': 20},
                    {'room_number': '201', 'room_type': 'double', 'price': '12000.00', 'capacity': 2, 'size_sqm': 30},
                    {'room_number': '301', 'room_type': 'deluxe', 'price': '18000.00', 'capacity': 2, 'size_sqm': 40},
                ]
            }
        ]
        
        for hotel_data in hotels_data:
            # Extract rooms data
            rooms_data = hotel_data.pop('rooms')
            
            # Create hotel
            hotel, created = Hotel.objects.get_or_create(
                name=hotel_data['name'],
                defaults=hotel_data
            )
            
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created hotel: {hotel.display_name}'))
                
                # Create rooms for this hotel
                for room_data in rooms_data:
                    Room.objects.create(
                        hotel=hotel,
                        room_number=room_data['room_number'],
                        room_type=room_data['room_type'],
                        price_per_night=Decimal(room_data['price']),
                        capacity=room_data['capacity'],
                        size_sqm=room_data['size_sqm'],
                        bed_type='Double Bed' if room_data['room_type'] != 'single' else 'Single Bed',
                        description=f'Comfortable {room_data["room_type"]} room with modern amenities.',
                        amenities=['Air Conditioning', 'TV', 'Mini Bar', 'Safe', 'Coffee/Tea Maker'],
                        images=[f'https://images.unsplash.com/photo-1631049307264-da0ec9d70304?ixlib=rb-4.0.3&auto=format&fit=crop&w=400&q=80']
                    )
                
                self.stdout.write(self.style.SUCCESS(f'Created {len(rooms_data)} rooms for {hotel.display_name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Hotel {hotel.display_name} already exists'))
        
        self.stdout.write(self.style.SUCCESS('Initial data setup completed!'))
