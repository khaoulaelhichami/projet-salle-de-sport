<template>
  <header class="topbar">
    <div class="topbar-left">
      <button class="menu-btn" @click="$emit('toggle-sidebar')">☰</button>
      <h1 class="page-title">{{ pageTitle }}</h1>
    </div>
    <div class="topbar-right">
      <div class="notif-wrap" v-if="unreadCount > 0">
        <span class="notif-badge">{{ unreadCount }}</span>
        🔔
      </div>
      <div class="user-info">
        <div class="avatar">{{ initials }}</div>
        <div class="user-meta">
          <span class="user-name">{{ auth.user?.first_name || auth.user?.email }}</span>
          <span class="user-role">{{ roleLabel }}</span>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed, ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { notificationsApi } from '@/services/api'

defineEmits(['toggle-sidebar'])

const auth = useAuthStore()
const route = useRoute()
const unreadCount = ref(0)

const titleMap = {
  '/admin/dashboard': 'Dashboard',
  '/admin/members': 'Members',
  '/admin/coaches': 'Coaches',
  '/admin/classes': 'Classes',
  '/admin/memberships': 'Memberships',
  '/admin/payments': 'Payments',
  '/admin/attendance': 'Attendance',
  '/admin/equipments': 'Equipment',
  '/admin/notifications': 'Notifications',
  '/coach/dashboard': 'Dashboard',
  '/coach/classes': 'My Classes',
  '/coach/attendance': 'Attendance',
  '/member/dashboard': 'Dashboard',
  '/member/membership': 'My Membership',
  '/member/classes': 'Classes',
  '/member/attendance': 'My Attendance',
  '/member/payments': 'Payment History',
  '/member/notifications': 'Notifications',
  '/profile': 'Profile',
}

const pageTitle = computed(() => titleMap[route.path] || 'GymVue')
const initials = computed(() => {
  const u = auth.user
  if (!u) return '?'
  return ((u.first_name?.[0] || '') + (u.last_name?.[0] || '')).toUpperCase() || u.email?.[0].toUpperCase()
})
const roleLabel = computed(() => {
  const r = auth.user?.role
  if (r === 'admin') return 'Administrator'
  if (r === 'coach') return 'Coach'
  return 'Member'
})

onMounted(async () => {
  try {
    const { data } = await notificationsApi.list()
    const items = data.results || data
    unreadCount.value = Array.isArray(items) ? items.filter(n => !n.is_read).length : 0
  } catch {}
})
</script>

<style scoped>
.topbar {
  height: 70px;
  background: white;
  border-bottom: 1px solid #e2e8f0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  position: sticky;
  top: 0;
  z-index: 50;
  box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.topbar-left { display: flex; align-items: center; gap: 16px; }
.menu-btn {
  background: none;
  border: none;
  font-size: 1.3rem;
  cursor: pointer;
  color: #64748b;
  padding: 4px 8px;
  border-radius: 6px;
}
.menu-btn:hover { background: #f1f5f9; }
.page-title { font-size: 1.3rem; font-weight: 600; color: #1e293b; }
.topbar-right { display: flex; align-items: center; gap: 16px; }
.notif-wrap { position: relative; font-size: 1.2rem; cursor: pointer; }
.notif-badge {
  position: absolute;
  top: -6px; right: -6px;
  background: #ef4444;
  color: white;
  font-size: 0.65rem;
  font-weight: 700;
  width: 18px; height: 18px;
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
}
.user-info { display: flex; align-items: center; gap: 10px; }
.avatar {
  width: 38px; height: 38px;
  background: linear-gradient(135deg, #3b82f6, #0ea5e9);
  border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  color: white;
  font-weight: 700;
  font-size: 0.85rem;
}
.user-meta { display: flex; flex-direction: column; }
.user-name { font-size: 0.875rem; font-weight: 600; color: #1e293b; }
.user-role { font-size: 0.75rem; color: #64748b; }
</style>
