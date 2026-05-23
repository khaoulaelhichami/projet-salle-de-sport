<template>
  <div class="page">
    <div class="page-header">
      <h2>Attendance Records</h2>
      <button @click="openModal()" class="btn-primary">+ Record Check-in</button>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search member..." class="search-input" />
        <input v-model="dateFilter" type="date" class="filter-select" />
        <span class="count-badge">{{ filtered.length }} records</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Member</th><th>Check-in</th><th>Check-out</th><th>Duration</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="a in filtered" :key="a.id">
              <td>
                <div class="user-cell">
                  <div class="avatar">{{ initials(a.member_detail) }}</div>
                  <span>{{ a.member_detail?.first_name }} {{ a.member_detail?.last_name }}</span>
                </div>
              </td>
              <td>{{ formatDt(a.check_in) }}</td>
              <td>{{ a.check_out ? formatDt(a.check_out) : '<span class="active-now">Active</span>' }}</td>
              <td>{{ a.duration ? a.duration + 'h' : '—' }}</td>
              <td>
                <div class="actions">
                  <button @click="deleteRecord(a.id)" class="btn-icon">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="5" class="empty">No records found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Record Attendance</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="save">
          <div class="form-group">
            <label>Member</label>
            <select v-model="form.member">
              <option v-for="u in members" :key="u.id" :value="u.id">{{ u.first_name }} {{ u.last_name }}</option>
            </select>
          </div>
          <div class="form-row">
            <div class="form-group"><label>Check-in</label><input v-model="form.check_in" type="datetime-local" required /></div>
            <div class="form-group"><label>Check-out</label><input v-model="form.check_out" type="datetime-local" /></div>
          </div>
          <div v-if="formError" class="form-error">{{ formError }}</div>
          <div class="modal-footer">
            <button type="button" @click="showModal = false" class="btn-cancel">Cancel</button>
            <button type="submit" class="btn-primary" :disabled="saving">{{ saving ? 'Saving...' : 'Save' }}</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { attendanceApi, authApi } from '@/services/api'

const records = ref([])
const members = ref([])
const search = ref('')
const dateFilter = ref('')
const showModal = ref(false)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return records.value.filter(r => {
    const name = `${r.member_detail?.first_name || ''} ${r.member_detail?.last_name || ''}`.toLowerCase()
    const matchName = name.includes(s) || r.member_detail?.email?.toLowerCase().includes(s)
    const matchDate = !dateFilter.value || r.check_in?.startsWith(dateFilter.value)
    return matchName && matchDate
  })
})

function initials(u) {
  if (!u) return '?'
  return ((u.first_name?.[0] || '') + (u.last_name?.[0] || '')).toUpperCase() || '?'
}
function formatDt(dt) { if (!dt) return '—'; return new Date(dt).toLocaleString() }

async function load() {
  const [att, us] = await Promise.all([attendanceApi.list(), authApi.members()])
  records.value = att.data.results || att.data
  members.value = us.data.results || us.data
}

function openModal() {
  formError.value = ''
  const now = new Date().toISOString().slice(0, 16)
  form.value = { member: '', check_in: now, check_out: '' }
  showModal.value = true
}

async function save() {
  saving.value = true; formError.value = ''
  try {
    await attendanceApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

async function deleteRecord(id) {
  if (!confirm('Delete record?')) return
  try { await attendanceApi.delete(id); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #14b8a6; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; align-items: center; flex-wrap: wrap; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; max-width: 240px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.count-badge { font-size: 0.8rem; color: #64748b; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.user-cell { display: flex; align-items: center; gap: 10px; }
.avatar { width: 32px; height: 32px; background: #14b8a6; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: 700; font-size: 0.75rem; flex-shrink: 0; }
.active-now { color: #16a34a; font-weight: 600; font-size: 0.8rem; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 460px; }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-header h3 { font-size: 1.1rem; font-weight: 700; }
.close-btn { background: none; border: none; font-size: 1.2rem; cursor: pointer; color: #94a3b8; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input, .form-group select { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; }
.form-error { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; background: #fee2e2; padding: 10px; border-radius: 6px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; }
.btn-cancel { padding: 9px 18px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; }
</style>
