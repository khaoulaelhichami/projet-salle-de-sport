<template>
  <aside class="sidebar" :class="{ collapsed }">
    <div class="sidebar-header">
      <div class="logo">
        <div class="logo-icon">💪</div>
        <span class="logo-text" v-show="!collapsed">GymVue</span>
      </div>
      <button class="collapse-btn" @click="$emit('toggle')">
        <span>{{ collapsed ? '→' : '←' }}</span>
      </button>
    </div>

    <nav class="sidebar-nav">
      <template v-if="auth.isAdmin">
        <div class="nav-section-label" v-show="!collapsed">Admin</div>
        <RouterLink v-for="item in adminLinks" :key="item.path" :to="item.path" class="nav-item" :title="item.label">
          <span class="nav-icon">{{ item.icon }}</span>
          <span class="nav-label" v-show="!collapsed">{{ item.label }}</span>
        </RouterLink>
      </template>

      <template v-if="auth.isCoach">
        <div class="nav-section-label" v-show="!collapsed">Coach</div>
        <RouterLink v-for="item in coachLinks" :key="item.path" :to="item.path" class="nav-item" :title="item.label">
          <span class="nav-icon">{{ item.icon }}</span>
          <span class="nav-label" v-show="!collapsed">{{ item.label }}</span>
        </RouterLink>
      </template>

      <template v-if="auth.isMember">
        <div class="nav-section-label" v-show="!collapsed">Member</div>
        <RouterLink v-for="item in memberLinks" :key="item.path" :to="item.path" class="nav-item" :title="item.label">
          <span class="nav-icon">{{ item.icon }}</span>
          <span class="nav-label" v-show="!collapsed">{{ item.label }}</span>
        </RouterLink>
      </template>

      <div class="nav-divider"></div>
      <RouterLink to="/profile" class="nav-item" title="Profile">
        <span class="nav-icon">👤</span>
        <span class="nav-label" v-show="!collapsed">Profile</span>
      </RouterLink>
      <button class="nav-item logout-btn" @click="handleLogout" title="Logout">
        <span class="nav-icon">🚪</span>
        <span class="nav-label" v-show="!collapsed">Logout</span>
      </button>
    </nav>
  </aside>
</template>

<script setup>
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'

defineProps({ collapsed: Boolean })
defineEmits(['toggle'])

const auth = useAuthStore()
const router = useRouter()

const adminLinks = [
  { path: '/admin/dashboard', icon: '📊', label: 'Dashboard' },
  { path: '/admin/members', icon: '👥', label: 'Members' },
  { path: '/admin/coaches', icon: '🏋️', label: 'Coaches' },
  { path: '/admin/classes', icon: '📅', label: 'Classes' },
  { path: '/admin/calendar', icon: '📆', label: 'Calendar' },
  { path: '/admin/memberships', icon: '🎫', label: 'Memberships' },
  { path: '/admin/payments', icon: '💳', label: 'Payments' },
  { path: '/admin/attendance', icon: '✅', label: 'Attendance' },
  { path: '/admin/equipments', icon: '🔧', label: 'Equipment' },
  { path: '/admin/notifications', icon: '🔔', label: 'Notifications' },
]

const coachLinks = [
  { path: '/coach/dashboard', icon: '📊', label: 'Dashboard' },
  { path: '/coach/classes', icon: '📅', label: 'My Classes' },
  { path: '/coach/calendar', icon: '📆', label: 'Calendar' },
  { path: '/coach/attendance', icon: '✅', label: 'Attendance' },
]

const memberLinks = [
  { path: '/member/dashboard', icon: '📊', label: 'Dashboard' },
  { path: '/member/membership', icon: '🎫', label: 'Membership' },
  { path: '/member/classes', icon: '📅', label: 'Classes' },
  { path: '/member/calendar', icon: '📆', label: 'Calendar' },
  { path: '/member/attendance', icon: '✅', label: 'Attendance' },
  { path: '/member/payments', icon: '💳', label: 'Payments' },
  { path: '/member/notifications', icon: '🔔', label: 'Notifications' },
]

async function handleLogout() {
  await auth.logout()
  router.push('/login')
}
</script>

<style scoped>
.sidebar {
  position: fixed;
  top: 0; left: 0;
  width: 260px;
  height: 100vh;
  background: #0f172a;
  color: #e2e8f0;
  display: flex;
  flex-direction: column;
  transition: width .3s ease;
  z-index: 100;
  overflow: hidden;
}
.sidebar.collapsed { width: 72px; }
.sidebar-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20px 16px;
  border-bottom: 1px solid #1e293b;
  min-height: 70px;
}
.logo { display: flex; align-items: center; gap: 10px; }
.logo-icon { font-size: 1.5rem; }
.logo-text { font-size: 1.25rem; font-weight: 700; color: #38bdf8; white-space: nowrap; }
.collapse-btn {
  background: #1e293b;
  border: none;
  color: #94a3b8;
  width: 28px; height: 28px;
  border-radius: 6px;
  cursor: pointer;
  display: flex; align-items: center; justify-content: center;
  font-size: 0.85rem;
  flex-shrink: 0;
}
.collapse-btn:hover { color: #e2e8f0; background: #334155; }
.sidebar-nav { flex: 1; padding: 12px 8px; overflow-y: auto; overflow-x: hidden; }
.nav-section-label {
  font-size: 0.65rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.1em;
  color: #475569;
  padding: 8px 12px 4px;
  white-space: nowrap;
}
.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 8px;
  color: #94a3b8;
  text-decoration: none;
  cursor: pointer;
  border: none;
  background: none;
  width: 100%;
  text-align: left;
  font-size: 0.9rem;
  transition: all .15s ease;
  white-space: nowrap;
  margin-bottom: 2px;
}
.nav-item:hover { background: #1e293b; color: #e2e8f0; }
.nav-item.router-link-active { background: #0f4c81; color: #38bdf8; }
.nav-icon { font-size: 1.1rem; flex-shrink: 0; width: 20px; text-align: center; }
.nav-divider { height: 1px; background: #1e293b; margin: 8px 0; }
.logout-btn:hover { background: #450a0a; color: #fca5a5; }
</style>
