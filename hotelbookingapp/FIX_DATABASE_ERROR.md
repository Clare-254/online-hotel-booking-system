# 🛠️ FIXING THE DATABASE ERROR

## Error: `no such table: accounts_customuser`

This error occurs because Django cannot find the user table in the database. Here are the solutions:

## 🚀 SOLUTION 1: Use the Reset Script (RECOMMENDED)

1. **Double-click `reset_database.bat`** (for Windows)
   OR
   Run `reset_database.ps1` (for PowerShell)

2. **Wait for completion** - This will:
   - Delete the old database
   - Create fresh migrations
   - Apply all migrations
   - Create admin user
   - Set up sample data

3. **Run the server:**
   ```bash
   python manage.py runserver
   ```

## 🔧 SOLUTION 2: Manual Step-by-Step

Open Command Prompt in the project folder and run these commands EXACTLY:

```bash
# Step 1: Delete old database
del db.sqlite3

# Step 2: Create migrations
python manage.py makemigrations accounts

# Step 3: Apply migrations
python manage.py migrate

# Step 4: Create admin user
python manage.py createsuperuser
```

When creating the superuser, enter:
- Username: `admin`
- Email: `admin@hotelhub.com`
- Password: `admin123`
- First name: `System`
- Last name: `Administrator`

# Step 5: Add sample data
python manage.py setup_initial_data

# Step 6: Run server
python manage.py runserver
```

## 🔍 SOLUTION 3: Check Common Issues

### Issue 1: Virtual Environment
Make sure you're in a virtual environment:
```bash
# Create if not exists
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install Django if needed
pip install django==5.2.7
```

### Issue 2: Python Path
Make sure you're running commands from the correct directory:
```
c:\Users\ROYAL PALM SERVER\Desktop\online hotel booking system\hotelbookingapp>
```

### Issue 3: Django Installation
Check Django is installed:
```bash
python -c "import django; print(django.get_version())"
```

## ✅ What Should Happen After Fix

1. **Admin Panel Works**: http://127.0.0.1:8000/admin/
2. **Main Site Works**: http://127.0.0.1:8000/
3. **Can Login**: Use admin/admin123
4. **Sample Data**: 5 hotels with rooms available

## 🆘 If Still Not Working

1. **Restart your computer** (sometimes helps)
2. **Use a different terminal** (PowerShell instead of CMD)
3. **Check Python version**: `python --version` (should be 3.8+)
4. **Delete the entire project folder** and start fresh

## 📞 Support

If none of these solutions work, the issue might be:
- Python installation problems
- Permission issues
- Antivirus blocking file operations

Try running Command Prompt as Administrator and retry the reset script.
