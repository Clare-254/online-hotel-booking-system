@echo off
echo RESETTING HOTELHUB DATABASE COMPLETELY...
echo.

echo Step 1: Deleting existing database...
if exist db.sqlite3 (
    del db.sqlite3
    echo Database deleted successfully.
) else (
    echo No existing database found.
)

echo.
echo Step 2: Deleting migration files...
if exist accounts\migrations (
    rmdir /s /q accounts\migrations
    echo Migration files deleted.
) else (
    echo No migration files found.
)

echo.
echo Step 3: Creating new migrations directory...
mkdir accounts\migrations
echo. > accounts\migrations\__init__.py

echo.
echo Step 4: Creating fresh migrations...
python manage.py makemigrations accounts
if %errorlevel% neq 0 (
    echo Error creating migrations!
    pause
    exit /b 1
)

echo.
echo Step 5: Applying migrations...
python manage.py migrate
if %errorlevel% neq 0 (
    echo Error applying migrations!
    pause
    exit /b 1
)

echo.
echo Step 6: Creating superuser...
echo from accounts.models import CustomUser > create_admin.py
echo CustomUser.objects.create_superuser('admin', 'admin@hotelhub.com', 'admin123', first_name='System', last_name='Administrator', role='system_admin') >> create_admin.py
python manage.py shell < create_admin.py
del create_admin.py

echo.
echo Step 7: Setting up initial data...
python manage.py setup_initial_data
if %errorlevel% neq 0 (
    echo Warning: Initial data setup failed, but basic setup is complete.
)

echo.
echo ========================================
echo DATABASE RESET COMPLETED SUCCESSFULLY!
echo ========================================
echo.
echo You can now run the server with: python manage.py runserver
echo.
echo Default admin login:
echo Username: admin
echo Password: admin123
echo.
echo The admin panel is available at: http://127.0.0.1:8000/admin/
echo.
pause
