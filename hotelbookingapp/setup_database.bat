@echo off
echo Setting up HotelHub Database...
echo.

echo Step 1: Creating migrations...
python manage.py makemigrations
if %errorlevel% neq 0 (
    echo Error creating migrations!
    pause
    exit /b 1
)

echo.
echo Step 2: Applying migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo Error applying migrations!
    pause
    exit /b 1
)

echo.
echo Step 3: Setting up initial data...
python manage.py setup_initial_data
if %errorlevel% neq 0 (
    echo Error setting up initial data!
    pause
    exit /b 1
)

echo.
echo Database setup completed successfully!
echo.
echo You can now run the server with: python manage.py runserver
echo.
echo Default admin login:
echo Username: admin
echo Password: admin123
echo.
pause
