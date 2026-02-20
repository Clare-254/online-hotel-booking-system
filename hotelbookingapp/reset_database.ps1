Write-Host "RESETTING HOTELHUB DATABASE COMPLETELY..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Deleting existing database..." -ForegroundColor Yellow
if (Test-Path "db.sqlite3") {
    Remove-Item "db.sqlite3"
    Write-Host "Database deleted successfully." -ForegroundColor Green
} else {
    Write-Host "No existing database found." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Step 2: Deleting migration files..." -ForegroundColor Yellow
if (Test-Path "accounts\migrations") {
    Remove-Item "accounts\migrations" -Recurse -Force
    Write-Host "Migration files deleted." -ForegroundColor Green
} else {
    Write-Host "No migration files found." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Step 3: Creating new migrations directory..." -ForegroundColor Yellow
New-Item -ItemType Directory -Path "accounts\migrations" -Force | Out-Null
New-Item -ItemType File -Path "accounts\migrations\__init__.py" -Force | Out-Null

Write-Host ""
Write-Host "Step 4: Creating fresh migrations..." -ForegroundColor Yellow
python manage.py makemigrations accounts
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error creating migrations!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Step 5: Applying migrations..." -ForegroundColor Yellow
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error applying migrations!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Step 6: Creating superuser..." -ForegroundColor Yellow
$adminScript = @"
from accounts.models import CustomUser
CustomUser.objects.create_superuser('admin', 'admin@hotelhub.com', 'admin123', first_name='System', last_name='Administrator', role='system_admin')
"@
$adminScript | python manage.py shell

Write-Host ""
Write-Host "Step 7: Setting up initial data..." -ForegroundColor Yellow
python manage.py setup_initial_data
if ($LASTEXITCODE -ne 0) {
    Write-Host "Warning: Initial data setup failed, but basic setup is complete." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "DATABASE RESET COMPLETED SUCCESSFULLY!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "You can now run the server with: python manage.py runserver" -ForegroundColor Cyan
Write-Host ""
Write-Host "Default admin login:" -ForegroundColor Cyan
Write-Host "Username: admin" -ForegroundColor White
Write-Host "Password: admin123" -ForegroundColor White
Write-Host ""
Write-Host "The admin panel is available at: http://127.0.0.1:8000/admin/" -ForegroundColor Cyan
Write-Host ""
Read-Host "Press Enter to exit"
