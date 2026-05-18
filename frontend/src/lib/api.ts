const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

interface ApiOptions extends RequestInit {
  token?: string;
}

async function apiRequest<T>(endpoint: string, options: ApiOptions = {}): Promise<T> {
  const { token, ...fetchOptions } = options;
  
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
    ...options.headers,
  };

  if (token) {
    (headers as Record<string, string>)['Authorization'] = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...fetchOptions,
    headers,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: 'An error occurred' }));
    throw new Error(error.detail || `HTTP error! status: ${response.status}`);
  }

  return response.json();
}

// Auth API
export const authApi = {
  login: (email: string, password: string) =>
    apiRequest<{ access_token: string; token_type: string }>('/auth/login', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({ username: email, password }),
    }),
  signup: (data: { name: string; email: string; password: string; department?: string; phone?: string }) =>
    apiRequest<{ id: number; name: string; email: string }>('/auth/signup', {
      method: 'POST',
      body: JSON.stringify(data),
    }),
  me: (token: string) =>
    apiRequest<User>('/auth/me', { token }),
};

// Types
export interface User {
  id: string;
  name: string;
  email: string;
  department?: string;
  phone?: string;
  role?: string;
}

export interface Location {
  id: string;
  name: string;
  description?: string;
}

export interface Category {
  id: string;
  name: string;
  description?: string;
}

export interface InventoryItem {
  id: string;
  serial_number: string;
  name: string;
  description?: string;
  type: string;
  status: string;
  purchase_date: string;
  used_date?: string;
  returned_date?: string;
  location_id?: string;
  assigned_user_id?: string;
  category_id?: string;
  category?: Category;
}

export interface Assignment {
  id: string;
  inventory_item_id: string;
  user_id: string;
  assigned_date: string;
  returned_date?: string;
  notes?: string;
}

export interface MaintenanceRecord {
  id: string;
  inventory_item_id: string;
  maintenance_type: string;
  description?: string;
  performed_by: string;
  maintenance_date: string;
  next_due_date?: string;
  status: string;
}

export interface RepairRecord {
  id: string;
  inventory_item_id: string;
  description: string;
  reported_by: string;
  reported_at: string;
}

export interface DisposalRecord {
  id: string;
  inventory_item_id: string;
  disposed_by: string;
  reason: string;
  disposed_at: string;
}

export interface PaginatedResponse<T> {
  total: number;
  skip: number;
  limit: number;
  items: T[];
}

// Users API
export const usersApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<User>>(`/users/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<User>(`/users/${id}`, { token }),
  create: (token: string, data: Omit<User, 'id'> & { password: string }) =>
    apiRequest<User>('/users/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<User>) =>
    apiRequest<User>(`/users/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/users/${id}`, { method: 'DELETE', token }),
};

// Locations API
export const locationsApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<Location>>(`/locations/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<Location>(`/locations/${id}`, { token }),
  create: (token: string, data: Omit<Location, 'id'>) =>
    apiRequest<Location>('/locations/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<Location>) =>
    apiRequest<Location>(`/locations/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/locations/${id}`, { method: 'DELETE', token }),
};

// Inventory API
export const inventoryApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<InventoryItem>>(`/inventory/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<InventoryItem>(`/inventory/${id}`, { token }),
  create: (token: string, data: Omit<InventoryItem, 'id'>) =>
    apiRequest<InventoryItem>('/inventory/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<InventoryItem>) =>
    apiRequest<InventoryItem>(`/inventory/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/inventory/${id}`, { method: 'DELETE', token }),
};

// Assignments API
export const assignmentsApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<Assignment>>(`/assignments/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<Assignment>(`/assignments/${id}`, { token }),
  create: (token: string, data: Omit<Assignment, 'id'>) =>
    apiRequest<Assignment>('/assignments/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<Assignment>) =>
    apiRequest<Assignment>(`/assignments/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/assignments/${id}`, { method: 'DELETE', token }),
};

// Maintenance API
export const maintenanceApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<MaintenanceRecord>>(`/maintenance/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<MaintenanceRecord>(`/maintenance/${id}`, { token }),
  create: (token: string, data: Omit<MaintenanceRecord, 'id'>) =>
    apiRequest<MaintenanceRecord>('/maintenance/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<MaintenanceRecord>) =>
    apiRequest<MaintenanceRecord>(`/maintenance/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/maintenance/${id}`, { method: 'DELETE', token }),
};

// Repairs API
export const repairsApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<RepairRecord>>(`/repairs/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: string) =>
    apiRequest<RepairRecord>(`/repairs/${id}`, { token }),
  create: (token: string, data: Omit<RepairRecord, 'id'>) =>
    apiRequest<RepairRecord>('/repairs/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: string, data: Partial<RepairRecord>) =>
    apiRequest<RepairRecord>(`/repairs/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: string) =>
    apiRequest<void>(`/repairs/${id}`, { method: 'DELETE', token }),
};



// Disposals API
export const disposalsApi = {
  list: (token: string, skip = 0, limit = 100) =>
    apiRequest<PaginatedResponse<DisposalRecord>>(`/disposals/?skip=${skip}&limit=${limit}`, { token }),
  get: (token: string, id: number) =>
    apiRequest<DisposalRecord>(`/disposals/${id}`, { token }),
  create: (token: string, data: Omit<DisposalRecord, 'id'>) =>
    apiRequest<DisposalRecord>('/disposals/', { method: 'POST', body: JSON.stringify(data), token }),
  update: (token: string, id: number, data: Partial<DisposalRecord>) =>
    apiRequest<DisposalRecord>(`/disposals/${id}`, { method: 'PUT', body: JSON.stringify(data), token }),
  delete: (token: string, id: number) =>
    apiRequest<void>(`/disposals/${id}`, { method: 'DELETE', token }),
};
