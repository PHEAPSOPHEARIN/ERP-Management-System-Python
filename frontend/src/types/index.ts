// User Types
export interface User {
  id: number;
  username: string;
  email: string;
  first_name: string;
  last_name: string;
  role: string;
  department: string;
  phone: string;
}

// Employee Types
export interface Employee {
  id: number;
  employee_id: string;
  first_name: string;
  last_name: string;
  full_name: string;
  email: string;
  phone: string;
  department: number;
  department_name: string;
  position: string;
  employment_type: string;
  employment_status: string;
  hire_date: string;
  salary: number;
}

// Department Types
export interface Department {
  id: number;
  name: string;
  code: string;
  description: string;
  manager: number | null;
  manager_name?: string;
  employee_count: number;
  budget: number;
  is_active: boolean;
}

// Product Types
export interface Product {
  id: number;
  sku: string;
  name: string;
  category: number;
  category_name: string;
  description: string;
  cost_price: number;
  selling_price: number;
  unit_of_measure: string;
  is_active: boolean;
  profit_margin: number;
}

// Inventory Types
export interface InventoryProduct {
  id: number;
  name: string;
  sku: string;
  category: number;
  unit_price: number;
  cost_price: number;
  quantity_in_stock: number;
  reorder_level: number;
  is_low_stock: boolean;
  is_active: boolean;
}

// Sales Types
export interface SalesOrder {
  id: number;
  order_number: string;
  customer: number;
  customer_name: string;
  order_date: string;
  status: string;
  subtotal: number;
  tax: number;
  total: number;
}

// Purchase Types
export interface PurchaseOrder {
  id: number;
  order_number: string;
  supplier: number;
  supplier_name: string;
  order_date: string;
  status: string;
  total: number;
}

// Finance Types
export interface Invoice {
  id: number;
  invoice_number: string;
  customer: number;
  customer_name: string;
  invoice_date: string;
  due_date: string;
  status: string;
  total_amount: number;
  paid_amount: number;
  balance_due: number;
}

export interface Account {
  id: number;
  account_number: string;
  name: string;
  account_type: string;
  balance: number;
  is_active: boolean;
}

// API Response Types
export interface PaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}
