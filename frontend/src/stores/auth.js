import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authApi } from '@/services/api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(JSON.parse(localStorage.getItem('user') || 'null'))
  const accessToken = ref(localStorage.getItem('access_token') || null)
  const refreshToken = ref(localStorage.getItem('refresh_token') || null)

  const isAuthenticated = computed(() => !!accessToken.value)
  const isAdmin = computed(() => user.value?.role === 'admin' || user.value?.is_superuser)
  const isCoach = computed(() => user.value?.role === 'coach')
  const isMember = computed(() => user.value?.role === 'member')
  const userRole = computed(() => user.value?.role || null)

  function setAuth(data) {
    user.value = data.user
    accessToken.value = data.access
    refreshToken.value = data.refresh
    localStorage.setItem('user', JSON.stringify(data.user))
    localStorage.setItem('access_token', data.access)
    localStorage.setItem('refresh_token', data.refresh)
  }

  async function login(credentials) {
    const { data } = await authApi.login(credentials)
    setAuth(data)
    return data
  }

  async function register(payload) {
    const { data } = await authApi.register(payload)
    setAuth(data)
    return data
  }

  async function logout() {
    try {
      if (refreshToken.value) await authApi.logout(refreshToken.value)
    } catch {}
    user.value = null
    accessToken.value = null
    refreshToken.value = null
    localStorage.removeItem('user')
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  }

  async function fetchProfile() {
    const { data } = await authApi.profile()
    user.value = data
    localStorage.setItem('user', JSON.stringify(data))
    return data
  }

  return {
    user, isAuthenticated, isAdmin, isCoach, isMember, userRole,
    login, register, logout, fetchProfile, setAuth,
  }
})
