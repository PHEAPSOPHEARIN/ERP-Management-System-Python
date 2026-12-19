import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests if available
api.interceptors.request.use(
  (config) => {
    if (typeof window !== 'undefined') {
      const token = localStorage.getItem('access_token');
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Handle token refresh on 401
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;
      
      if (typeof window !== 'undefined') {
        try {
          const refreshToken = localStorage.getItem('refresh_token');
          const response = await axios.post(`${API_URL}/auth/refresh/`, {
            refresh: refreshToken,
          });
          
          const { access } = response.data;
          localStorage.setItem('access_token', access);
          
          originalRequest.headers.Authorization = `Bearer ${access}`;
          return api(originalRequest);
        } catch (err) {
          localStorage.removeItem('access_token');
          localStorage.removeItem('refresh_token');
          window.location.href = '/login';
          return Promise.reject(err);
        }
      }
    }
    
    return Promise.reject(error);
  }
);

export default api;

// API methods
export const authAPI = {
  login: (credentials: { username: string; password: string }) =>
    api.post('/auth/login/', credentials),
  register: (userData: any) => api.post('/auth/register/', userData),
  getProfile: () => api.get('/auth/profile/'),
};

export const employeesAPI = {
  getEmployees: (params?: any) => api.get('/employees/', { params }),
  getEmployee: (id: number) => api.get(`/employees/${id}/`),
  createEmployee: (data: any) => api.post('/employees/', data),
  updateEmployee: (id: number, data: any) => api.put(`/employees/${id}/`, data),
  deleteEmployee: (id: number) => api.delete(`/employees/${id}/`),
};

export const departmentsAPI = {
  getDepartments: (params?: any) => api.get('/departments/', { params }),
  getDepartment: (id: number) => api.get(`/departments/${id}/`),
  createDepartment: (data: any) => api.post('/departments/', data),
  updateDepartment: (id: number, data: any) => api.put(`/departments/${id}/`, data),
  deleteDepartment: (id: number) => api.delete(`/departments/${id}/`),
};

export const inventoryAPI = {
  getProducts: (params?: any) => api.get('/inventory/products/', { params }),
  getProduct: (id: number) => api.get(`/inventory/products/${id}/`),
  createProduct: (data: any) => api.post('/inventory/products/', data),
  updateProduct: (id: number, data: any) => api.put(`/inventory/products/${id}/`, data),
  deleteProduct: (id: number) => api.delete(`/inventory/products/${id}/`),
  getCategories: () => api.get('/inventory/categories/'),
};

export const productsAPI = {
  getProducts: (params?: any) => api.get('/products/', { params }),
  getProduct: (id: number) => api.get(`/products/${id}/`),
  createProduct: (data: any) => api.post('/products/', data),
  updateProduct: (id: number, data: any) => api.put(`/products/${id}/`, data),
  deleteProduct: (id: number) => api.delete(`/products/${id}/`),
  getCategories: () => api.get('/products/categories/'),
};

export const salesAPI = {
  getOrders: (params?: any) => api.get('/sales/orders/', { params }),
  getOrder: (id: number) => api.get(`/sales/orders/${id}/`),
  createOrder: (data: any) => api.post('/sales/orders/', data),
  updateOrder: (id: number, data: any) => api.put(`/sales/orders/${id}/`, data),
};

export const purchasesAPI = {
  getOrders: (params?: any) => api.get('/purchases/orders/', { params }),
  getOrder: (id: number) => api.get(`/purchases/orders/${id}/`),
  createOrder: (data: any) => api.post('/purchases/orders/', data),
  updateOrder: (id: number, data: any) => api.put(`/purchases/orders/${id}/`, data),
};

export const financeAPI = {
  getAccounts: (params?: any) => api.get('/finance/accounts/', { params }),
  getAccount: (id: number) => api.get(`/finance/accounts/${id}/`),
  createAccount: (data: any) => api.post('/finance/accounts/', data),
  
  getInvoices: (params?: any) => api.get('/finance/invoices/', { params }),
  getInvoice: (id: number) => api.get(`/finance/invoices/${id}/`),
  createInvoice: (data: any) => api.post('/finance/invoices/', data),
  
  getTransactions: (params?: any) => api.get('/finance/transactions/', { params }),
  createTransaction: (data: any) => api.post('/finance/transactions/', data),
};

export const reportsAPI = {
  getDashboardStats: () => api.get('/reports/dashboard/'),
  getSalesReport: (params?: any) => api.get('/reports/sales/', { params }),
  getInventoryReport: () => api.get('/reports/inventory/'),
};
