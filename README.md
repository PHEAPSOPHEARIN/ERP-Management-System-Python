# ERP Management System

A comprehensive ERP (Enterprise Resource Planning) Management System built with Django REST Framework for the backend and Next.js for the frontend.

## Project Structure

```
erp/
├── backend/
│   ├── config/                 # Django project settings
│   ├── apps/
│   │   ├── core/              # Core utilities and base models
│   │   ├── accounts/          # User authentication
│   │   ├── employees/         # Employee management
│   │   ├── departments/       # Department management
│   │   ├── inventory/         # Stock management
│   │   ├── products/          # Product catalog
│   │   ├── sales/             # Sales orders
│   │   ├── purchases/         # Purchase orders
│   │   ├── finance/           # Financial management
│   │   └── reports/           # Reporting and analytics
│   ├── requirements.txt
│   └── manage.py
│
├── frontend/
│   ├── src/
│   │   ├── app/               # Next.js app router pages
│   │   ├── components/        # Reusable UI components
│   │   ├── features/          # Feature-specific components
│   │   ├── hooks/             # Custom React hooks
│   │   ├── services/          # API services
│   │   ├── types/             # TypeScript types
│   │   └── utils/             # Utility functions
│   ├── package.json
│   └── tsconfig.json
│
├── docker-compose.yml
└── README.md
```

## Prerequisites

- Python 3.8+ (Download from https://www.python.org/downloads/)
- Node.js 18+ (Already installed: v22.14.0)
- PostgreSQL or SQLite (for database)

## Quick Start

### Backend Setup (Django)

1. Install Python from https://www.python.org/downloads/ (required)

2. Navigate to backend directory:
   ```bash
   cd backend
   ```

3. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Run migrations:
   ```bash
   python manage.py migrate
   ```

6. Create superuser:
   ```bash
   python manage.py createsuperuser
   ```

7. Run development server:
   ```bash
   python manage.py runserver
   ```

Backend will run on http://localhost:8000

### Frontend Setup (Next.js)

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run development server:
   ```bash
   npm run dev
   ```

Frontend will run on http://localhost:3000

## Features

### Backend (Django REST Framework)

#### Core Modules
- **Core App**: Base models and utilities
- **Accounts**: User authentication with JWT
- **Employees**: Employee management and HR
- **Departments**: Organizational structure
- **Inventory**: Stock management and tracking
- **Products**: Enhanced product catalog
- **Sales**: Sales order processing
- **Purchases**: Purchase order management
- **Finance**: Accounting, invoicing, payments
- **Reports**: Analytics and reporting

#### Key Features
- RESTful API with pagination and filtering
- JWT Authentication
- Role-based access control
- Comprehensive admin panel
- Advanced filtering and search
- Database transactions
- API documentation

### Frontend (Next.js + TypeScript)

#### Structure
- **App Router**: Modern Next.js 14 routing
- **Components**: Reusable UI components
- **Features**: Module-specific components
- **Hooks**: Custom React hooks
- **Services**: API client services
- **Types**: TypeScript type definitions
- **Utils**: Helper functions

#### Key Features
- Server-side rendering (SSR)
- TypeScript for type safety
- Tailwind CSS for styling
- Responsive design
- Dark mode support
- Form validation
- Real-time data updates

## Environment Variables

### Backend (.env)
```
SECRET_KEY=your-secret-key
DEBUG=True
DATABASE_URL=sqlite:///db.sqlite3
ALLOWED_HOSTS=localhost,127.0.0.1
CORS_ALLOWED_ORIGINS=http://localhost:3000
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

## Tech Stack

### Backend
- **Framework**: Django 5.0+
- **API**: Django REST Framework 3.14+
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: PostgreSQL / SQLite
- **Language**: Python 3.11+

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: React 18 + TypeScript
- **Styling**: Tailwind CSS 3.4+
- **HTTP Client**: Axios
- **State Management**: React Hooks

### DevOps
- **Containerization**: Docker & Docker Compose
- **Database**: PostgreSQL 15
- **Web Server**: Nginx (production)
- **Process Manager**: Gunicorn (production)

## License

MIT
