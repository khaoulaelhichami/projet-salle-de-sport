<template>
  <div class="page">
    <div class="page-header">
      <h2>Attendance Overview</h2>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="dateFilter" type="date" class="filter-select" />
        <span class="count-badge">{{ records.length }} records</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Member</th><th>Check-in</th><th>Check-out</th><th>Duration</th></tr>
          </thead>
          <tbody>
            <tr v-for="a in records" :key="a.id">
              <td>{{ a.member_detail?.first_name }} {{ a.member_detail?.last_name }}</td>
              <td>{{ formatDt(a.check_in) }}</td>
              <td>{{ a.check_out ? formatDt(a.check_out) : 'Still in gym' }}</td>
              <td>{{ a.duration ? a.duration + 'h' : '—' }}</td>
            </tr>
            <tr v-if="records.length === 0"><td colspan="4" class="empty">No attendance records.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, watch, onMounted } from 'vue'
import { attendanceApi } from '@/services/api'

const records = ref([])
const dateFilter = ref(new Date().toISOString().split('T')[0])

function formatDt(dt) { return dt ? new Date(dt).toLocaleString() : '—' }

async function load() {
  try {
    const params = dateFilter.value ? { date: dateFilter.value } : {}
    const { data } = await attendanceApi.list(params)
    records.value = data.results || data
  } catch {}
}

watch(dateFilter, load)
onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; align-items: center; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.count-badge { font-size: 0.8rem; color: #64748b; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
