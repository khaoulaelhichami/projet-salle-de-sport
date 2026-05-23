<template>
  <div class="page">
    <div class="page-header">
      <h2>Memberships</h2>
      <button @click="openModal()" class="btn-primary">+ New Membership</button>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <select v-model="statusFilter" class="filter-select">
          <option value="">All Statuses</option>
          <option value="active">Active</option>
          <option value="expired">Expired</option>
          <option value="suspended">Suspended</option>
          <option value="pending">Pending</option>
        </select>
        <span class="count-badge">{{ filtered.length }} records</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Member</th><th>Type</th><th>Start</th><th>End</th><th>Price</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="m in filtered" :key="m.id">
              <td>{{ m.member_detail?.first_name }} {{ m.member_detail?.last_name }}<br><small>{{ m.member_detail?.email }}</small></td>
              <td><span class="type-badge">{{ m.membership_type_display }}</span></td>
              <td>{{ m.start_date }}</td>
              <td>{{ m.end_date }}</td>
              <td><strong>${{ m.price }}</strong></td>
              <td><span class="badge" :class="m.status">{{ m.status_display }}</span></td>
              <td>
                <div class="actions">
                  <button @click="openModal(m)" class="btn-icon">✏️</button>
                  <button @click="deleteMembership(m.id)" class="btn-icon">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="7" class="empty">No memberships found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editing ? 'Edit Membership' : 'New Membership' }}</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="save">
          <div class="form-group">
            <label>Member</label>
            <select v-model="form.member">
              <option v-for="u in members" :key="u.id" :value="u.id">{{ u.first_name }} {{ u.last_name }} ({{ u.email }})</option>
            </select>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Type</label>
              <select v-model="form.membership_type" @change="updatePrice">
                <option value="monthly">Monthly</option>
                <option value="quarterly">Quarterly</option>
                <option value="semi_annual">Semi-Annual</option>
                <option value="annual">Annual</option>
              </select>
            </div>
            <div class="form-group"><label>Price ($)</label><input v-model="form.price" type="number" step="0.01" required /></div>
          </div>
          <div class="form-row">
            <div class="form-group"><label>Start Date</label><input v-model="form.start_date" type="date" required /></div>
            <div class="form-group"><label>End Date</label><input v-model="form.end_date" type="date" required /></div>
          </div>
          <div class="form-group">
            <label>Status</label>
            <select v-model="form.status">
              <option value="active">Active</option>
              <option value="pending">Pending</option>
              <option value="expired">Expired</option>
              <option value="suspended">Suspended</option>
            </select>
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
import { membershipsApi, authApi } from '@/services/api'

const memberships = ref([])
const members = ref([])
const statusFilter = ref('')
const showModal = ref(false)
const editing = ref(null)
const saving = ref(false)
const formError = ref('')
const form = ref({})
const prices = { monthly: 49.99, quarterly: 129.99, semi_annual: 239.99, annual: 399.99 }
const durations = { monthly: 30, quarterly: 90, semi_annual: 180, annual: 365 }

const filtered = computed(() =>
  memberships.value.filter(m => !statusFilter.value || m.status === statusFilter.value)
)

async function load() {
  const [ms, us] = await Promise.all([membershipsApi.list(), authApi.members()])
  memberships.value = ms.data.results || ms.data
  members.value = us.data.results || us.data
}

function updatePrice() {
  form.value.price = prices[form.value.membership_type]
  if (form.value.start_date) {
    const d = new Date(form.value.start_date)
    d.setDate(d.getDate() + durations[form.value.membership_type])
    form.value.end_date = d.toISOString().split('T')[0]
  }
}

function openModal(m = null) {
  editing.value = m; formError.value = ''
  const today = new Date().toISOString().split('T')[0]
  form.value = m
    ? { member: m.member, membership_type: m.membership_type, start_date: m.start_date, end_date: m.end_date, price: m.price, status: m.status }
    : { member: '', membership_type: 'monthly', start_date: today, end_date: '', price: 49.99, status: 'active' }
  showModal.value = true
}

async function save() {
  saving.value = true; formError.value = ''
  try {
    if (editing.value) await membershipsApi.update(editing.value.id, form.value)
    else await membershipsApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

async function deleteMembership(id) {
  if (!confirm('Delete membership?')) return
  try { await membershipsApi.delete(id); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #22c55e; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.count-badge { font-size: 0.8rem; color: #64748b; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; } td small { color: #94a3b8; }
.type-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; background: #eff6ff; color: #1d4ed8; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.active { background: #dcfce7; color: #15803d; } .expired { background: #fee2e2; color: #991b1b; } .suspended { background: #fef3c7; color: #92400e; } .pending { background: #f3f4f6; color: #374151; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 500px; max-height: 90vh; overflow-y: auto; }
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
