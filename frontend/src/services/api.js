import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Auth APIs
export const authAPI = {
  register: (username, email, password) =>
    api.post('/auth/register', { username, email, password }),
  login: (email, password) =>
    api.post('/auth/login', { email, password }),
  getCurrentUser: (userId) =>
    api.get(`/auth/me?user_id=${userId}`),
};

// Chat APIs
export const chatAPI = {
  sendMessage: (userId, message) =>
    api.post('/chat/message', { user_id: userId, message }),
  getHistory: (userId, limit = 50) => {
    // Don't make API call if userId is null or 'null'
    if (!userId || userId === 'null') {
      return Promise.reject(new Error('User not logged in'));
    }
    return api.get(`/chat/history/${userId}?limit=${limit}`);
  },
  clearHistory: (userId) =>
    api.delete(`/chat/clear/${userId}`),
};

// FAQ APIs
export const faqAPI = {
  getAll: (category = null) =>
    api.get('/faqs', { params: { category } }),
  getById: (faqId) =>
    api.get(`/faqs/${faqId}`),
  create: (question, answer, category, keywords) =>
    api.post('/faqs', { question, answer, category, keywords }),
  update: (faqId, updates) =>
    api.put(`/faqs/${faqId}`, updates),
  delete: (faqId) =>
    api.delete(`/faqs/${faqId}`),
};

// Order APIs
export const orderAPI = {
  getStatus: (orderId) =>
    api.get(`/orders/${orderId}`),
  getProducts: (category = null) =>
    api.get('/orders', { params: { category } }),
};

// Ticket APIs
export const ticketAPI = {
  create: (userId, subject, description, category, priority = 'medium') =>
    api.post('/tickets', { user_id: userId, subject, description, category, priority }),
  getById: (ticketId) =>
    api.get(`/tickets/${ticketId}`),
  getUserTickets: (userId, status = null) =>
    api.get(`/tickets/user/${userId}`, { params: { status } }),
  updateStatus: (ticketId, status) =>
    api.put(`/tickets/${ticketId}`, { status }),
};

// Admin APIs
export const adminAPI = {
  getAnalytics: () =>
    api.get('/admin/analytics'),
  getUnresolvedQueries: () =>
    api.get('/admin/unresolved-queries'),
  getChatLogs: (userId = null, limit = 100) =>
    api.get('/admin/chat-logs', { params: { user_id: userId, limit } }),
  getFAQCoverage: () =>
    api.get('/admin/faq-coverage'),
};

export default api;
