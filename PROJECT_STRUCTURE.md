# ERP Management System - Project Structure

## Complete Directory Structure

```
erp/
├── backend/
│   ├── config/                     # Django project configuration
│   │   ├── __init__.py
│   │   ├── settings.py            # Main settings
│   │   ├── urls.py                # URL routing
│   │   ├── wsgi.py                # WSGI config
│   │   └── asgi.py                # ASGI config
│   │
│   ├── apps/                       # Django applications
│   │   ├── __init__.py
│   │   │
│   │   ├── core/                  # Core utilities
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── admin.py
│   │   │   └── models.py          # Base models (TimeStampedModel, AddressModel)
│   │   │
│   │   ├── accounts/              # User authentication
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # Custom User model
│   │   │   ├── serializers.py     # User serializers
│   │   │   ├── views.py           # Auth views
│   │   │   ├── urls.py            # Auth routes
│   │   │   └── admin.py
│   │   │
│   │   ├── employees/             # Employee management
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # Employee model
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── departments/           # Department management
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # Department model
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── inventory/             # Stock management
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # Product, Category, StockMovement
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── products/              # Product catalog
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # ProductCategory, Product
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── sales/                 # Sales orders
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # SalesOrder, SalesOrderItem
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── purchases/             # Purchase orders
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # PurchaseOrder, PurchaseOrderItem
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── finance/               # Financial management
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py          # Account, Transaction, Invoice, Payment
│   │   │   ├── serializers.py
│   │   │   ├── views.py
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── reports/               # Analytics & reporting
│   │   │   ├── __init__.py
│   │   │   ├── apps.py
│   │   │   ├── models.py
│   │   │   ├── views.py           # Report views
│   │   │   ├── urls.py
│   │   │   └── admin.py
│   │   │
│   │   ├── customers/             # Customer management (legacy)
│   │   │   └── [files...]
│   │   │
│   │   └── suppliers/             # Supplier management (legacy)
│   │       └── [files...]
│   │
│   ├── manage.py                  # Django management script
│   ├── requirements.txt           # Python dependencies
│   ├── Dockerfile                 # Docker configuration
│   ├── .env.example               # Environment variables template
│   └── .gitignore                 # Git ignore rules
│
├── frontend/
│   ├── src/
│   │   ├── app/                   # Next.js App Router
│   │   │   ├── layout.tsx         # Root layout
│   │   │   ├── page.tsx           # Home page
│   │   │   ├── globals.css        # Global styles
│   │   │   ├── login/
│   │   │   │   └── page.tsx       # Login page
│   │   │   └── dashboard/
│   │   │       └── page.tsx       # Dashboard page
│   │   │
│   │   ├── components/            # Reusable UI components
│   │   │   └── Navbar.tsx         # Navigation bar
│   │   │
│   │   ├── features/              # Feature-specific components
│   │   │   └── employees/
│   │   │       └── EmployeeList.tsx
│   │   │
│   │   ├── hooks/                 # Custom React hooks
│   │   │   └── useAuth.ts         # Authentication hook
│   │   │
│   │   ├── lib/                   # Legacy API utilities (kept for backward compatibility)
│   │   │   └── api.ts
│   │   │
│   │   ├── services/              # API services (new location)
│   │   │   └── api.ts             # Main API client
│   │   │
│   │   ├── types/                 # TypeScript type definitions
│   │   │   └── index.ts           # Type definitions
│   │   │
│   │   └── utils/                 # Utility functions
│   │       └── format.ts          # Formatting utilities
│   │
│   ├── package.json               # Node dependencies
│   ├── tsconfig.json              # TypeScript config
│   ├── next.config.ts             # Next.js config
│   ├── tailwind.config.ts         # Tailwind CSS config
│   ├── postcss.config.mjs         # PostCSS config
│   ├── Dockerfile                 # Docker configuration
│   ├── .eslintrc.json             # ESLint config
│   ├── .env.local.example         # Environment variables template
│   └── .gitignore                 # Git ignore rules
│
├── docker-compose.yml             # Docker Compose configuration
├── .gitignore                     # Root git ignore
├── README.md                      # Project documentation
└── PROJECT_STRUCTURE.md           # This file
```

## Module Descriptions

### Backend Modules

#### Core (`apps/core`)
- Base abstract models for reusability
- `TimeStampedModel`: Adds created_at and updated_at fields
- `AddressModel`: Provides address fields for entities

#### Accounts (`apps/accounts`)
- Custom User model with roles
- JWT authentication endpoints
- User registration and profile management

#### Employees (`apps/employees`)
- Employee information management
- HR data tracking
- Department associations
- Employment status and types

#### Departments (`apps/departments`)
- Organizational structure
- Department hierarchy
- Budget tracking
- Manager assignments

#### Inventory (`apps/inventory`)
- Stock level tracking
- Stock movements (in/out/adjustment)
- Product categories
- Low stock alerts

#### Products (`apps/products`)
- Enhanced product catalog
- Product categories with hierarchy
- Pricing and cost management
- Product attributes (manufacturer, brand, weight, etc.)

#### Sales (`apps/sales`)
- Sales order management
- Order items tracking
- Customer associations
- Order status workflow

#### Purchases (`apps/purchases`)
- Purchase order management
- Supplier associations
- Expected delivery tracking
- Purchase order items

#### Finance (`apps/finance`)
- Chart of accounts
- Financial transactions
- Invoice management
- Payment tracking
- Account balances

#### Reports (`apps/reports`)
- Dashboard statistics
- Sales reports
- Inventory reports
- Custom analytics endpoints

### Frontend Structure

#### App (`src/app`)
- Next.js 14 App Router pages
- Server and client components
- Layouts and routing

#### Components (`src/components`)
- Reusable UI components
- Shared across features
- Generic elements (buttons, cards, tables, etc.)

#### Features (`src/features`)
- Feature-specific components
- Module-based organization
- Self-contained business logic

#### Hooks (`src/hooks`)
- Custom React hooks
- State management
- Side effects handling

#### Services (`src/services`)
- API client configuration
- HTTP request handlers
- API endpoint definitions

#### Types (`src/types`)
- TypeScript interfaces
- Type definitions
- API response types

#### Utils (`src/utils`)
- Helper functions
- Formatters
- Common utilities

## API Architecture

### Authentication Flow
1. User logs in → receives JWT access + refresh tokens
2. Access token included in Authorization header
3. Refresh token used to get new access token
4. Automatic token refresh on 401 responses

### Pagination
All list endpoints support pagination:
- `page`: Page number
- `page_size`: Items per page (default: 10)

### Filtering
Supported filters vary by endpoint:
- Text search: `search=query`
- Field filters: `field_name=value`
- Date ranges: `start_date=YYYY-MM-DD&end_date=YYYY-MM-DD`

### Ordering
- `ordering=field_name` (ascending)
- `ordering=-field_name` (descending)

## Development Workflow

1. **Backend Changes**: Edit files in `backend/apps/`
2. **Frontend Changes**: Edit files in `frontend/src/`
3. **Database Changes**: Create migrations with `python manage.py makemigrations`
4. **New API Endpoint**: Add view → serializer → URL → update frontend service
5. **New Page**: Create in `frontend/src/app/` → add to navigation

## Best Practices

### Backend
- Use ViewSets for CRUD operations
- Leverage DRF's filtering and pagination
- Keep business logic in models
- Use serializers for validation
- Write tests for critical paths

### Frontend
- Keep components small and focused
- Use TypeScript for type safety
- Implement error boundaries
- Handle loading states
- Optimize re-renders with useMemo/useCallback

## Notes

- `customers` and `suppliers` apps are legacy - consider merging into a unified contacts/partners module
- Both `inventory` and `products` apps exist - `products` is the enhanced version
- API services exist in both `lib` and `services` - `services` is the preferred location
