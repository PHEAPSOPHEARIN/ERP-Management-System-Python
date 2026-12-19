# ERP Management System - Setup Guide

## Prerequisites Installation

### 1. Install Python (Windows)

1. **Download Python**
   - Visit: https://www.python.org/downloads/
   - Download Python 3.11 or higher
   - **Important**: Check "Add Python to PATH" during installation

2. **Verify Installation**
   ```bash
   python --version
   pip --version
   ```

### 2. Install Node.js (Already Installed)

You already have Node.js v22.14.0 installed. ✓

### 3. Install PostgreSQL (Optional - for production)

For development, SQLite works fine. For production:
- Download from: https://www.postgresql.org/download/windows/
- Install and remember your password

## Project Setup

### Quick Start (Local Development)

#### Step 1: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
copy .env.example .env

# Run migrations
python manage.py migrate

# Create superuser for admin panel
python manage.py createsuperuser
# Enter username, email, and password when prompted

# Start development server
python manage.py runserver
```

Backend will be available at: **http://localhost:8000**
Admin panel at: **http://localhost:8000/admin**

#### Step 2: Frontend Setup

**Important**: First, free up disk space on your D: drive (you encountered ENOSPC error earlier)

```bash
# Open a new terminal and navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Copy environment file
copy .env.local.example .env.local

# Start development server
npm run dev
```

Frontend will be available at: **http://localhost:3000**

### Docker Setup (Recommended for Production)

```bash
# From project root directory

# Build and start all services
docker-compose up -d

# Run migrations
docker-compose exec backend python manage.py migrate

# Create superuser
docker-compose exec backend python manage.py createsuperuser

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services:
- **Backend**: http://localhost:8000
- **Frontend**: http://localhost:3000
- **PostgreSQL**: localhost:5432

## First Time Setup Checklist

### Backend
- [ ] Python installed and in PATH
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Database migrations run
- [ ] Superuser created
- [ ] Dev server running on port 8000

### Frontend
- [ ] Node.js installed (already done ✓)
- [ ] Disk space available
- [ ] Dependencies installed
- [ ] Environment file configured
- [ ] Dev server running on port 3000

## Testing the Setup

### 1. Test Backend API

Open browser or use curl:

```bash
# Health check
curl http://localhost:8000/admin/

# API documentation
http://localhost:8000/api/
```

### 2. Test Frontend

Open browser:
```
http://localhost:3000
```

You should see the ERP home page.

### 3. Test Authentication

1. Navigate to: http://localhost:3000/login
2. Use the superuser credentials you created
3. You should be redirected to the dashboard

### 4. Test Admin Panel

1. Navigate to: http://localhost:8000/admin
2. Login with superuser credentials
3. Explore the admin interface

## Common Issues & Solutions

### Issue 1: "python is not recognized"
**Solution**: Python not in PATH. Reinstall Python and check "Add to PATH" option.

### Issue 2: "ENOSPC: no space left on device"
**Solution**: Free up disk space on D: drive. Delete unnecessary files or move to another drive.

### Issue 3: "Port 8000 already in use"
**Solution**: 
```bash
# Windows - find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Issue 4: "Module not found" errors
**Solution**: Make sure virtual environment is activated:
```bash
# Check if (venv) appears in prompt
venv\Scripts\activate
```

### Issue 5: Database errors
**Solution**: Delete db.sqlite3 and run migrations again:
```bash
del db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Issue 6: CORS errors in frontend
**Solution**: Check backend .env file has:
```
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

## Development Workflow

### Making Backend Changes

1. Activate virtual environment
2. Make changes to code
3. Create migrations if models changed:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
4. Restart server (Ctrl+C then run again)

### Making Frontend Changes

1. Changes are hot-reloaded automatically
2. If you add new dependencies:
   ```bash
   npm install package-name
   ```
3. If build fails, try:
   ```bash
   npm run build
   ```

## Next Steps

1. **Create Test Data**
   - Login to admin panel
   - Create some departments
   - Create some employees
   - Create product categories and products

2. **Explore API**
   - Use tools like Postman or Insomnia
   - Test API endpoints
   - Review API documentation

3. **Customize**
   - Modify models in `backend/apps/*/models.py`
   - Create new components in `frontend/src/components/`
   - Add new features in respective app directories

4. **Deploy**
   - Set up production database (PostgreSQL)
   - Configure environment variables
   - Set DEBUG=False
   - Use Docker Compose for deployment

## Useful Commands

### Backend
```bash
# Create new app
python manage.py startapp app_name

# Make migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Run tests
python manage.py test

# Shell
python manage.py shell
```

### Frontend
```bash
# Install dependencies
npm install

# Development server
npm run dev

# Production build
npm run build

# Start production server
npm start

# Lint code
npm run lint
```

### Docker
```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f [service_name]

# Execute command in container
docker-compose exec backend python manage.py migrate
docker-compose exec frontend npm install
```

## Support & Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **Next.js Documentation**: https://nextjs.org/docs
- **React Documentation**: https://react.dev/
- **Tailwind CSS**: https://tailwindcss.com/docs

## Project Structure Overview

```
erp/
├── backend/          # Django API
│   ├── config/      # Settings
│   └── apps/        # Feature modules
├── frontend/        # Next.js App
│   └── src/         # Source code
└── docker-compose.yml
```

For detailed structure, see `PROJECT_STRUCTURE.md`
