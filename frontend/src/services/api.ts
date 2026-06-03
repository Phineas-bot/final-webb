/**
 * API service layer
 */
import axios from 'axios'

const API_BASE = '/api/v1'

const apiClient = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  }
})

// Add token to requests
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

// Auth API
export const authAPI = {
  register: (username: string, email: string, password: string) =>
    apiClient.post('/auth/register', { username, email, password }),
  
  login: (username: string, password: string) =>
    apiClient.post('/auth/login', { username, password }),
}

// Opportunities API
export const opportunitiesAPI = {
  list: (params?: any) =>
    apiClient.get('/opportunities', { params }),
  
  getById: (id: number) =>
    apiClient.get(`/opportunities/${id}`),
  
  create: (data: any) =>
    apiClient.post('/opportunities', data),
  
  update: (id: number, data: any) =>
    apiClient.put(`/opportunities/${id}`, data),
  
  delete: (id: number) =>
    apiClient.delete(`/opportunities/${id}`),
  
  nearby: (latitude: number, longitude: number, radiusKm: number) =>
    apiClient.get('/opportunities/nearby', {
      params: { latitude, longitude, radius_km: radiusKm }
    }),
  
  save: (id: number) =>
    apiClient.post(`/opportunities/saved/${id}`),
  
  unsave: (id: number) =>
    apiClient.delete(`/opportunities/saved/${id}`),
  
  getSaved: (skip?: number, limit?: number) =>
    apiClient.get('/opportunities/saved/', { params: { skip, limit } }),
}

// Recommendations API
export const recommendationsAPI = {
  getRecommendations: (limit?: number) =>
    apiClient.get('/recommendations', { params: { limit } }),
}

// Analytics API
export const analyticsAPI = {
  summary: () =>
    apiClient.get('/analytics/summary'),
  
  regions: () =>
    apiClient.get('/analytics/regions'),
  
  categories: () =>
    apiClient.get('/analytics/categories'),
}

// GIS API
export const gisAPI = {
  heatmap: (category?: string, region?: string) =>
    apiClient.get('/gis/heatmap', { params: { category, region } }),
  
  clusters: (zoomLevel?: number, category?: string) =>
    apiClient.get('/gis/clusters', { params: { zoom_level: zoomLevel, category } }),
  
  regionsGeojson: () =>
    apiClient.get('/gis/regions-geojson'),
}

// Users API
export const usersAPI = {
  getCurrentUser: () =>
    apiClient.get('/users/me'),
  
  updateCurrentUser: (data: any) =>
    apiClient.put('/users/me', data),
  
  getProfile: () =>
    apiClient.get('/users/profile'),
  
  updateProfile: (data: any) =>
    apiClient.put('/users/profile', data),
}

export default apiClient
