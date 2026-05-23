import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' },
})

api.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')
  if (token) config.headers.Authorization = `Bearer ${token}`
  return config
})

api.interceptors.response.use(
  (res) => res,
  async (error) => {
    const original = error.config
    if (error.response?.status === 401 && !original._retry) {
      original._retry = true
      const refresh = localStorage.getItem('refresh_token')
      if (refresh) {
        try {
          const { data } = await axios.post('/api/auth/token/refresh/', { refresh })
          localStorage.setItem('access_token', data.access)
          original.headers.Authorization = `Bearer ${data.access}`
          return api(original)
        } catch {
          localStorage.removeItem('access_token')
          localStorage.removeItem('refresh_token')
          localStorage.removeItem('user')
          window.location.href = '/login'
        }
      }
    }
    return Promise.reject(error)
  },
)

export const authApi = {
  register: (data) => api.post('/auth/register/', data),
  login: (data) => api.post('/auth/login/', data),
  logout: (refresh) => api.post('/auth/logout/', { refresh }),
  profile: () => api.get('/auth/profile/'),
  updateProfile: (data) => api.patch('/auth/profile/', data),
  changePassword: (data) => api.post('/auth/change-password/', data),
  users: (params) => api.get('/auth/users/', { params }),
  userDetail: (id) => api.get(`/auth/users/${id}/`),
  updateUser: (id, data) => api.patch(`/auth/users/${id}/`, data),
  deleteUser: (id) => api.delete(`/auth/users/${id}/`),
  members: () => api.get('/auth/members/'),
  coaches: () => api.get('/auth/coaches/'),
}

export const membershipsApi = {
  list: (params) => api.get('/memberships/', { params }),
  my: () => api.get('/memberships/my/'),
  detail: (id) => api.get(`/memberships/${id}/`),
  create: (data) => api.post('/memberships/', data),
  update: (id, data) => api.patch(`/memberships/${id}/`, data),
  delete: (id) => api.delete(`/memberships/${id}/`),
}

export const paymentsApi = {
  list: (params) => api.get('/payments/', { params }),
  detail: (id) => api.get(`/payments/${id}/`),
  create: (data) => api.post('/payments/', data),
  update: (id, data) => api.patch(`/payments/${id}/`, data),
  delete: (id) => api.delete(`/payments/${id}/`),
  stats: () => api.get('/payments/stats/'),
}

export const classesApi = {
  list: (params) => api.get('/classes/', { params }),
  detail: (id) => api.get(`/classes/${id}/`),
  create: (data) => api.post('/classes/', data),
  update: (id, data) => api.patch(`/classes/${id}/`, data),
  delete: (id) => api.delete(`/classes/${id}/`),
  myClasses: () => api.get('/classes/my-classes/'),
  reservations: (params) => api.get('/classes/reservations/', { params }),
  reserve: (data) => api.post('/classes/reservations/', data),
  cancelReservation: (id) => api.delete(`/classes/reservations/${id}/`),
  updateReservation: (id, data) => api.patch(`/classes/reservations/${id}/`, data),
}

export const attendanceApi = {
  list: (params) => api.get('/attendance/', { params }),
  checkin: () => api.post('/attendance/checkin/'),
  checkout: () => api.post('/attendance/checkout/'),
  create: (data) => api.post('/attendance/', data),
  update: (id, data) => api.patch(`/attendance/${id}/`, data),
  delete: (id) => api.delete(`/attendance/${id}/`),
}

export const equipmentsApi = {
  list: () => api.get('/equipments/'),
  detail: (id) => api.get(`/equipments/${id}/`),
  create: (data) => api.post('/equipments/', data),
  update: (id, data) => api.patch(`/equipments/${id}/`, data),
  delete: (id) => api.delete(`/equipments/${id}/`),
  maintenance: (equipId) => api.get(`/equipments/${equipId}/maintenance/`),
  addMaintenance: (equipId, data) => api.post(`/equipments/${equipId}/maintenance/`, data),
}

export const notificationsApi = {
  list: () => api.get('/notifications/'),
  create: (data) => api.post('/notifications/create/', data),
  markRead: (id) => api.post(`/notifications/${id}/read/`),
  markAllRead: () => api.post('/notifications/read-all/'),
}

export const dashboardApi = {
  stats: () => api.get('/dashboard/stats/'),
}

export default api
