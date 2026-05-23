<template>
  <div class="page">
    <h2 class="page-title">My Membership</h2>

    <div v-if="activeMembership" class="membership-card active-card">
      <div class="card-label">Active Plan</div>
      <div class="card-type">{{ activeMembership.membership_type_display }}</div>
      <div class="card-period">{{ activeMembership.start_date }} → {{ activeMembership.end_date }}</div>
      <div class="card-price">${{ activeMembership.price }}</div>
      <div class="card-days" :class="urgencyClass">
        <template v-if="daysLeft > 0">{{ daysLeft }} days remaining</template>
        <template v-else>⚠️ Expired</template>
      </div>
      <div class="progress-bar-wrap">
        <div class="progress-bar" :style="{ width: progressPercent + '%' }"></div>
      </div>
    </div>
    <div v-else class="no-membership">
      <div class="no-icon">🎫</div>
      <h3>No Active Membership</h3>
      <p>Contact admin to get a membership plan.</p>
    </div>

    <div class="card history-card">
      <div class="card-header"><h3>Membership History</h3></div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Type</th><th>Start</th><th>End</th><th>Price</th><th>Status</th></tr>
          </thead>
          <tbody>
            <tr v-for="m in memberships" :key="m.id">
              <td>{{ m.membership_type_display }}</td>
              <td>{{ m.start_date }}</td>
              <td>{{ m.end_date }}</td>
              <td>${{ m.price }}</td>
              <td><span class="badge" :class="m.status">{{ m.status_display }}</span></td>
            </tr>
            <tr v-if="memberships.length === 0"><td colspan="5" class="empty">No membership history.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { membershipsApi } from '@/services/api'

const memberships = ref([])
const activeMembership = computed(() => memberships.value.find(m => m.status === 'active'))

const daysLeft = computed(() => {
  if (!activeMembership.value) return 0
  const end = new Date(activeMembership.value.end_date)
  const today = new Date()
  return Math.max(0, Math.ceil((end - today) / (1000 * 60 * 60 * 24)))
})

const totalDays = computed(() => {
  if (!activeMembership.value) return 1
  const start = new Date(activeMembership.value.start_date)
  const end = new Date(activeMembership.value.end_date)
  return Math.ceil((end - start) / (1000 * 60 * 60 * 24))
})

const progressPercent = computed(() => {
  const elapsed = totalDays.value - daysLeft.value
  return Math.min(100, Math.max(0, (elapsed / totalDays.value) * 100))
})

const urgencyClass = computed(() => {
  if (daysLeft.value <= 0) return 'expired'
  if (daysLeft.value <= 7) return 'urgent'
  if (daysLeft.value <= 30) return 'warning'
  return 'ok'
})

onMounted(async () => {
  try {
    const { data } = await membershipsApi.my()
    memberships.value = data.results || data
  } catch {}
})
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 24px; }
.page-title { font-size: 1.5rem; font-weight: 700; }
.membership-card {
  border-radius: 16px; padding: 28px; color: white;
  background: linear-gradient(135deg, #1d4ed8, #0369a1);
  position: relative; overflow: hidden;
}
.membership-card::before {
  content: ''; position: absolute; top: -60px; right: -60px;
  width: 200px; height: 200px; border-radius: 50%;
  background: rgba(255,255,255,0.08);
}
.card-label { font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.1em; color: rgba(255,255,255,0.7); margin-bottom: 8px; }
.card-type { font-size: 2rem; font-weight: 800; }
.card-period { color: rgba(255,255,255,0.8); margin-top: 4px; font-size: 0.9rem; }
.card-price { font-size: 1.5rem; font-weight: 700; margin-top: 12px; }
.card-days { font-weight: 600; margin-top: 8px; padding: 6px 16px; border-radius: 20px; display: inline-block; }
.ok { background: rgba(255,255,255,0.2); }
.warning { background: rgba(251,191,36,0.3); }
.urgent { background: rgba(239,68,68,0.4); }
.expired { background: rgba(239,68,68,0.6); }
.progress-bar-wrap { background: rgba(255,255,255,0.2); border-radius: 10px; height: 8px; margin-top: 16px; }
.progress-bar { background: rgba(255,255,255,0.9); border-radius: 10px; height: 100%; transition: width .5s ease; }
.no-membership { background: white; border-radius: 16px; padding: 48px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.no-icon { font-size: 3rem; margin-bottom: 16px; }
.no-membership h3 { font-size: 1.2rem; font-weight: 600; color: #1e293b; }
.no-membership p { color: #64748b; margin-top: 4px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.card-header { margin-bottom: 16px; }
.card-header h3 { font-size: 1rem; font-weight: 600; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.active { background: #dcfce7; color: #15803d; } .expired { background: #fee2e2; color: #991b1b; } .suspended { background: #fef3c7; color: #92400e; } .pending { background: #f3f4f6; color: #374151; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
