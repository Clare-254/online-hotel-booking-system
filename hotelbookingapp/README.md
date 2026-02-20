# HotelHub - Online Hotel Booking System

A comprehensive hotel booking system built with Django for final year project demonstration.

## Features

### Customer Features
- User registration and authentication
- Search and filter hotels
- View hotel details and room availability
- Book rooms online
- Make secure payments
- View booking history
- Cancel bookings
- Leave reviews and ratings

### Hotel Admin Features
- Manage hotel information
- Add and update rooms
- Set room prices and availability
- Manage bookings
- View booking reports
- Confirm or reject reservations

### System Admin Features
- Manage all users
- Manage all hotels
- View system statistics
- Generate comprehensive reports
- System configuration

## Technology Stack

- **Backend**: Django 5.2.7
- **Frontend**: Django Templates with Bootstrap 5
- **Database**: SQLite (for development)
- **Authentication**: Django's built-in authentication system
- **Styling**: Bootstrap 5, Font Awesome, Google Fonts

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Setup Instructions

**⚠️ IMPORTANT: First, set up the database!**

The error you're seeing (`no such table: accounts_customuser`) happens because the database tables haven't been created yet. Follow these steps:

#### Option 1: Use the automated setup script (Recommended)

1. **Navigate to the project directory:**
   ```bash
   cd "c:\Users\ROYAL PALM SERVER\Desktop\online hotel booking system\hotelbookingapp"
   ```

2. **Run the setup script:**
   - **Double-click** `setup_database.bat` (for Windows Command Prompt)
   - OR run `setup_database.ps1` (for PowerShell)

3. **Start the server:**
   ```bash
   python manage.py runserver
   ```

#### Option 2: Manual setup

1. **Navigate to the project directory:**
   ```bash
   cd "c:\Users\ROYAL PALM SERVER\Desktop\online hotel booking system\hotelbookingapp"
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Django:**
   ```bash
   pip install django==5.2.7
   pip install pillow  # For image handling
   ```

5. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Set up initial data:**
   ```bash
   python manage.py setup_initial_data
   ```

7. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main website: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Default Login Credentials

- **System Admin**: 
  - Username: `admin`
  - Password: `admin123`

## Project Structure

```
hotelbookingapp/
├── hotelbookingapp/          # Main Django project
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── accounts/                # Main application
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── forms.py            # Django forms
│   ├── urls.py             # App URLs
│   ├── admin.py            # Admin configuration
│   ├── templates/accounts/ # HTML templates
│   └── management/commands/ # Custom management commands
├── media/                  # User uploaded files
├── static/                 # Static files (CSS, JS, images)
├── db.sqlite3             # SQLite database
└── manage.py              # Django management script
```

## Database Models

### Core Models
- **CustomUser**: Extended user model with roles (customer, hotel_admin, system_admin)
- **Hotel**: Hotel information with amenities and location
- **Room**: Room details with pricing and availability
- **Booking**: Booking information with status tracking
- **Payment**: Payment details with multiple payment methods
- **Review**: Hotel reviews and ratings

## Available Hotels

The system comes pre-configured with 5 hotels:

1. **Hillton Hotel Nairobi** - 5-star luxury hotel in CBD
2. **Savannah Hotel Mombasa** - 4-star beachfront resort
3. **Sandland Hotel Watamu** - 4-star eco-friendly resort
4. **Spring Hotel Nakuru** - 3-star hotel near Lake Nakuru
5. **Greenvalley Hotel Kisumu** - 3-star sustainable hotel

## Features Implementation Status

### ✅ Completed
- User authentication and role-based access control
- Database models and relationships
- Hotel listing and search functionality
- Beautiful responsive UI with Bootstrap 5
- Hotel detail pages
- Booking system
- Admin panel integration
- Initial data setup

### 🚧 In Progress
- Payment integration system
- Review and rating system
- Hotel admin dashboard
- System admin reporting

### 📋 Planned
- Email notifications
- Advanced search filters
- Mobile app API
- Payment gateway integration (M-Pesa, PayPal)
- Real-time availability updates

## Security Features

- Password hashing using Django's built-in authentication
- CSRF protection
- Role-based access control
- Input validation and sanitization
- Secure file uploads

## Deployment

For production deployment:

1. **Set environment variables**
   ```bash
   export DEBUG=False
   export SECRET_KEY='your-secret-key'
   export ALLOWED_HOSTS='yourdomain.com'
   ```

2. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

3. **Use production database** (PostgreSQL recommended)

4. **Set up web server** (Apache/Nginx with Gunicorn/uWSGI)

## Contributing

This is a final year project demonstration. Feel free to extend and improve upon the existing functionality.

## License

This project is for educational purposes only.

## Support

For any questions or issues, please refer to the Django documentation or contact the project developer.

---

**Note**: This project is designed as a comprehensive demonstration of web development skills for academic purposes. It includes best practices in Django development, responsive design, and modern web technologies.
