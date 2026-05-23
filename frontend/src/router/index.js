import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const routes = [
  { path: '/login', name: 'Login', component: () => import('@/views/Login.vue'), meta: { guestOnly: true } },
  { path: '/register', name: 'Register', component: () => import('@/views/Register.vue'), meta: { guestOnly: true } },

  {
    path: '/',
    component: () => import('@/layouts/AppLayout.vue'),
    meta: { requiresAuth: true },
    children: [
      { path: '', redirect: to => {
        const auth = useAuthStore()
        if (auth.isAdmin) return '/admin/dashboard'
        if (auth.isCoach) return '/coach/dashboard'
        return '/member/dashboard'
      }},

      // Admin routes
      { path: 'admin/dashboard', name: 'AdminDashboard', component: () => import('@/views/admin/Dashboard.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/members', name: 'AdminMembers', component: () => import('@/views/admin/Members.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/coaches', name: 'AdminCoaches', component: () => import('@/views/admin/Coaches.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/classes', name: 'AdminClasses', component: () => import('@/views/admin/Classes.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/memberships', name: 'AdminMemberships', component: () => import('@/views/admin/Memberships.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/payments', name: 'AdminPayments', component: () => import('@/views/admin/Payments.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/attendance', name: 'AdminAttendance', component: () => import('@/views/admin/Attendance.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/equipments', name: 'AdminEquipments', component: () => import('@/views/admin/Equipments.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/notifications', name: 'AdminNotifications', component: () => import('@/views/admin/Notifications.vue'), meta: { requiresAuth: true, role: 'admin' } },
      { path: 'admin/calendar', name: 'AdminCalendar', component: () => import('@/views/ClassCalendar.vue'), meta: { requiresAuth: true, role: 'admin' } },

      // Coach routes
      { path: 'coach/dashboard', name: 'CoachDashboard', component: () => import('@/views/coach/Dashboard.vue'), meta: { requiresAuth: true, role: 'coach' } },
      { path: 'coach/classes', name: 'CoachClasses', component: () => import('@/views/coach/Classes.vue'), meta: { requiresAuth: true, role: 'coach' } },
      { path: 'coach/attendance', name: 'CoachAttendance', component: () => import('@/views/coach/Attendance.vue'), meta: { requiresAuth: true, role: 'coach' } },
      { path: 'coach/calendar', name: 'CoachCalendar', component: () => import('@/views/ClassCalendar.vue'), meta: { requiresAuth: true, role: 'coach' } },

      // Member routes
      { path: 'member/dashboard', name: 'MemberDashboard', component: () => import('@/views/member/Dashboard.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/membership', name: 'MemberMembership', component: () => import('@/views/member/Membership.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/classes', name: 'MemberClasses', component: () => import('@/views/member/Classes.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/attendance', name: 'MemberAttendance', component: () => import('@/views/member/Attendance.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/payments', name: 'MemberPayments', component: () => import('@/views/member/Payments.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/notifications', name: 'MemberNotifications', component: () => import('@/views/member/Notifications.vue'), meta: { requiresAuth: true, role: 'member' } },
      { path: 'member/calendar', name: 'MemberCalendar', component: () => import('@/views/ClassCalendar.vue'), meta: { requiresAuth: true, role: 'member' } },

      // Shared
      { path: 'profile', name: 'Profile', component: () => import('@/views/Profile.vue'), meta: { requiresAuth: true } },
    ]
  },

  { path: '/:pathMatch(.*)*', redirect: '/login' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() { return { top: 0 } },
})

router.beforeEach((to) => {
  const auth = useAuthStore()

  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return { name: 'Login', query: { redirect: to.fullPath } }
  }

  if (to.meta.guestOnly && auth.isAuthenticated) {
    if (auth.isAdmin) return { path: '/admin/dashboard' }
    if (auth.isCoach) return { path: '/coach/dashboard' }
    return { path: '/member/dashboard' }
  }

  if (to.meta.role === 'admin' && !auth.isAdmin) {
    if (auth.isCoach) return { path: '/coach/dashboard' }
    return { path: '/member/dashboard' }
  }
  if (to.meta.role === 'coach' && !auth.isCoach && !auth.isAdmin) {
    return { path: '/member/dashboard' }
  }
})

export default router
