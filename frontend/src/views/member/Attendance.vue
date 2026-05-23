<template>
  <div class="page">
    <div class="page-header">
      <h2>My Attendance</h2>
      <div class="checkin-area">
        <button v-if="!checkedIn" @click="checkIn" class="checkin-btn" :disabled="loading">
          {{ loading ? '...' : '✅ Check In' }}
        </button>
        <button v-else @click="checkOut" class="checkout-btn" :disabled="loading">
          {{ loading ? '...' : '🚪 Check Out' }}
        </button>
      </div>
    </div>

    <div class="stats-row">
      <div class="stat-mini"><div class="sv">{{ thisMonth }}</div><div class="sl">This Month</div></div>
      <div class="stat-mini"><div class="sv">{{ totalVisits }}</div><div class="sl">Total Visits</div></div>
      <div class="stat-mini"><div class="sv">{{ avgDuration }}h</div><div class="sl">Avg Duration</div></div>
    </div>

    <div class="card">
      <div class="card-header"><h3>Attendance History</h3></div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Date</th><th>Check-in</th><th>Check-out</th><th>Duration</th></tr>
          </thead>
          <tbody>
            <tr v-for="a in records" :key="a.id">
              <td>{{ formatDate(a.check_in) }}</td>
              <td>{{ formatTime(a.check_in) }}</td>
              <td>{{ a.check_out ? formatTime(a.check_out) : '<span style="color:#22c55e;font-weight:600">Active</span>' }}</td>
              <td>{{ a.duration ? a.duration + 'h' : '—' }}</td>
            </tr>
            <tr v-if="records.length === 0"><td colspan="4" class="empty">No attendance records yet.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { attendanceApi } from '@/services/api'

const records = ref([])
const checkedIn = ref(false)
const loading = ref(false)

const now = new Date()
const thisMonth = computed(() => records.value.filter(a => {
  const d = new Date(a.check_in)
  return d.getMonth() === now.getMonth() && d.getFullYear() === now.getFullYear()
}).length)
const totalVisits = computed(() => records.value.length)
const avgDuration = computed(() => {
  const withDuration = records.value.filter(a => a.duration)
  if (!withDuration.length) return 0
  return (withDuration.reduce((s, a) => s + a.duration, 0) / withDuration.length).toFixed(1)
})

function formatDate(dt) { return dt ? new Date(dt).toLocaleDateString() : '—' }
function formatTime(dt) { return dt ? new Date(dt).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) : '—' }

async function load() {
  try {
    const { data } = await attendanceApi.list()
    records.value = data.results || data
    checkedIn.value = records.value.some(a => !a.check_out)
  } catch {}
}

async function checkIn() {
  loading.value = true
  try { await attendanceApi.checkin(); checkedIn.value = true; await load() }
  catch (e) { if (e.response?.data?.detail?.includes('Already')) checkedIn.value = true }
  finally { loading.value = false }
}
async function checkOut() {
  loading.value = true
  try { await attendanceApi.checkout(); checkedIn.value = false; await load() }
  finally { loading.value = false }
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.checkin-btn { padding: 10px 20px; background: #22c55e; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
.checkout-btn { padding: 10px 20px; background: #ef4444; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
.stats-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.stat-mini { background: white; border-radius: 12px; padding: 20px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.sv { font-size: 2rem; font-weight: 700; color: #1e293b; }
.sl { font-size: 0.8rem; color: #64748b; margin-top: 4px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.card-header { margin-bottom: 16px; }
.card-header h3 { font-size: 1rem; font-weight: 600; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
