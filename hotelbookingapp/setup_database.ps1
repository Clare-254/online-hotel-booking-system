Write-Host "Setting up HotelHub Database..." -ForegroundColor Green
Write-Host ""

Write-Host "Step 1: Creating migrations..." -ForegroundColor Yellow
python manage.py makemigrations
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error creating migrations!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Step 2: Applying migrations..." -ForegroundColor Yellow
python manage.py migrate
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error applying migrations!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Step 3: Setting up initial data..." -ForegroundColor Yellow
python manage.py setup_initial_data
if ($LASTEXITCODE -ne 0) {
    Write-Host "Error setting up initial data!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "Database setup completed successfully!" -ForegroundColor Green
Write-Host ""
Write-Host "You can now run the server with: python manage.py runserver" -ForegroundColor Cyan
Write-Host ""
Write-Host "Default admin login:" -ForegroundColor Cyan
Write-Host "Username: admin" -ForegroundColor White
Write-Host "Password: admin123" -ForegroundColor White
Write-Host ""
Read-Host "Press Enter to exit"
