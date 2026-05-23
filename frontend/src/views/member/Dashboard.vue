<template>
  <div class="dashboard">
    <div class="welcome-banner">
      <div>
        <h2>Welcome back, {{ auth.user?.first_name || 'Member' }}! 💪</h2>
        <p>Keep up the great work on your fitness journey.</p>
      </div>
      <div class="checkin-area">
        <button v-if="!checkedIn" @click="checkIn" class="checkin-btn" :disabled="checkingIn">
          {{ checkingIn ? '...' : '✅ Check In' }}
        </button>
        <button v-else @click="checkOut" class="checkout-btn" :disabled="checkingIn">
          {{ checkingIn ? '...' : '🚪 Check Out' }}
        </button>
      </div>
    </div>

    <div class="stats-grid">
      <div class="stat-card blue">
        <div class="stat-icon">🎫</div>
        <div class="stat-body">
          <div class="stat-value">{{ activeMembership ? activeMembership.membership_type_display : 'None' }}</div>
          <div class="stat-label">Membership Plan</div>
        </div>
      </div>
      <div class="stat-card" :class="daysLeftColor">
        <div class="stat-icon">📅</div>
        <div class="stat-body">
          <div class="stat-value">{{ daysLeft !== null ? daysLeft + ' days' : '—' }}</div>
          <div class="stat-label">Until Expiry</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">🏃</div>
        <div class="stat-body">
          <div class="stat-value">{{ attendanceCount }}</div>
          <div class="stat-label">Visits This Month</div>
        </div>
      </div>
      <div class="stat-card purple">
        <div class="stat-icon">📅</div>
        <div class="stat-body">
          <div class="stat-value">{{ myReservations.length }}</div>
          <div class="stat-label">Upcoming Classes</div>
        </div>
      </div>
    </div>

    <div class="content-grid">
      <div class="card">
        <div class="card-header">
          <h3>My Upcoming Classes</h3>
          <RouterLink to="/member/classes" class="view-all">View all →</RouterLink>
        </div>
        <div v-if="myReservations.length === 0" class="empty-state">No upcoming classes reserved.</div>
        <div v-for="r in myReservations.slice(0, 4)" :key="r.id" class="class-item">
          <div class="class-date-badge">
            <div class="day">{{ dayNum(r.class_detail?.date) }}</div>
            <div class="mon">{{ monthName(r.class_detail?.date) }}</div>
          </div>
          <div class="class-info">
            <div class="class-title">{{ r.class_detail?.title }}</div>
            <div class="class-meta">{{ r.class_detail?.start_time }} - {{ r.class_detail?.end_time }}</div>
          </div>
          <span class="res-badge" :class="r.status">{{ r.status }}</span>
        </div>
      </div>

      <div class="card">
        <div class="card-header">
          <h3>Notifications</h3>
          <RouterLink to="/member/notifications" class="view-all">View all →</RouterLink>
        </div>
        <div v-if="notifications.length === 0" class="empty-state">No notifications.</div>
        <div v-for="n in notifications.slice(0, 4)" :key="n.id" class="notif-item" :class="{ unread: !n.is_read }">
          <div class="notif-dot" :class="{ unread: !n.is_read }"></div>
          <div class="notif-body">
            <div class="notif-title">{{ n.title }}</div>
            <div class="notif-msg">{{ n.message }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { membershipsApi, classesApi, attendanceApi, notificationsApi } from '@/services/api'

const auth = useAuthStore()
const memberships = ref([])
const myReservations = ref([])
const attendanceList = ref([])
const notifications = ref([])
const checkedIn = ref(false)
const checkingIn = ref(false)

const activeMembership = computed(() => memberships.value.find(m => m.status === 'active'))
const daysLeft = computed(() => {
  if (!activeMembership.value) return null
  const end = new Date(activeMembership.value.end_date)
  const today = new Date()
  return Math.max(0, Math.ceil((end - today) / (1000 * 60 * 60 * 24)))
})
const daysLeftColor = computed(() => {
  const d = daysLeft.value
  if (d === null) return 'red'
  if (d <= 7) return 'red'
  if (d <= 30) return 'yellow'
  return 'green'
})
const now = new Date()
const attendanceCount = computed(() =>
  attendanceList.value.filter(a => {
    const d = new Date(a.check_in)
    return d.getMonth() === now.getMonth() && d.getFullYear() === now.getFullYear()
  }).length
)

function dayNum(d) { return d ? new Date(d).getDate() : '?' }
function monthName(d) { return d ? new Date(d).toLocaleString('default', { month: 'short' }) : '' }

async function checkIn() {
  checkingIn.value = true
  try { await attendanceApi.checkin(); checkedIn.value = true } catch (e) {
    if (e.response?.data?.detail?.includes('Already')) checkedIn.value = true
  } finally { checkingIn.value = false }
}
async function checkOut() {
  checkingIn.value = true
  try { await attendanceApi.checkout(); checkedIn.value = false } catch {} finally { checkingIn.value = false }
}

onMounted(async () => {
  const [ms, rs, att, ns] = await Promise.all([
    membershipsApi.my(),
    classesApi.reservations(),
    attendanceApi.list(),
    notificationsApi.list(),
  ])
  memberships.value = ms.data.results || ms.data
  myReservations.value = (rs.data.results || rs.data).filter(r => r.status === 'confirmed')
  attendanceList.value = att.data.results || att.data
  notifications.value = ns.data.results || ns.data
  checkedIn.value = attendanceList.value.some(a => !a.check_out)
})
</script>

<style scoped>
.dashboard { display: flex; flex-direction: column; gap: 24px; }
.welcome-banner {
  background: linear-gradient(135deg, #0ea5e9, #0369a1);
  border-radius: 16px; padding: 24px 28px; color: white;
  display: flex; justify-content: space-between; align-items: center;
}
.welcome-banner h2 { font-size: 1.5rem; font-weight: 700; }
.welcome-banner p { color: rgba(255,255,255,0.8); margin-top: 4px; }
.checkin-btn, .checkout-btn { padding: 12px 24px; border: none; border-radius: 10px; font-size: 0.95rem; font-weight: 600; cursor: pointer; transition: all .15s; }
.checkin-btn { background: white; color: #0369a1; }
.checkin-btn:hover { background: #f0f9ff; }
.checkout-btn { background: rgba(255,255,255,0.2); color: white; border: 1px solid rgba(255,255,255,0.4); }
.checkout-btn:hover { background: rgba(255,255,255,0.3); }
.stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.stat-card { background: white; border-radius: 12px; padding: 20px; display: flex; align-items: center; gap: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); border-left: 4px solid; }
.blue { border-color: #3b82f6; } .green { border-color: #22c55e; } .purple { border-color: #a855f7; } .yellow { border-color: #eab308; } .red { border-color: #ef4444; }
.stat-icon { font-size: 1.8rem; }
.stat-value { font-size: 1.25rem; font-weight: 700; color: #0f172a; }
.stat-label { font-size: 0.8rem; color: #64748b; }
.content-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.card-header h3 { font-size: 1rem; font-weight: 600; }
.view-all { font-size: 0.8rem; color: #3b82f6; text-decoration: none; }
.empty-state { text-align: center; color: #94a3b8; padding: 30px; font-size: 0.9rem; }
.class-item { display: flex; align-items: center; gap: 12px; padding: 10px; border-radius: 10px; background: #f8fafc; margin-bottom: 8px; }
.class-date-badge { background: #eff6ff; border-radius: 8px; padding: 6px 10px; text-align: center; min-width: 42px; }
.day { font-weight: 700; font-size: 1.1rem; color: #1d4ed8; }
.mon { font-size: 0.65rem; color: #64748b; text-transform: uppercase; }
.class-info { flex: 1; }
.class-title { font-weight: 600; font-size: 0.875rem; }
.class-meta { font-size: 0.75rem; color: #64748b; }
.res-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.7rem; font-weight: 600; text-transform: capitalize; background: #dcfce7; color: #15803d; }
.notif-item { display: flex; gap: 12px; padding: 10px; border-radius: 8px; margin-bottom: 8px; background: #f8fafc; }
.notif-item.unread { background: #eff6ff; }
.notif-dot { width: 8px; height: 8px; border-radius: 50%; background: #94a3b8; flex-shrink: 0; margin-top: 6px; }
.notif-dot.unread { background: #3b82f6; }
.notif-title { font-weight: 600; font-size: 0.85rem; }
.notif-msg { font-size: 0.8rem; color: #64748b; margin-top: 2px; }
@media (max-width: 1024px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 768px) { .content-grid { grid-template-columns: 1fr; } .welcome-banner { flex-direction: column; gap: 16px; } }
</style>
