<template>
  <div class="page">
    <div class="page-header">
      <h2>Payments</h2>
      <button @click="openModal()" class="btn-primary">+ Record Payment</button>
    </div>

    <div class="stats-row">
      <div class="mini-stat blue"><span class="ms-icon">💰</span><div><div class="ms-val">${{ stats.monthly_revenue?.toFixed(2) }}</div><div class="ms-lbl">This Month</div></div></div>
      <div class="mini-stat green"><span class="ms-icon">📊</span><div><div class="ms-val">${{ stats.annual_revenue?.toFixed(2) }}</div><div class="ms-lbl">This Year</div></div></div>
    </div>

    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search..." class="search-input" />
        <select v-model="statusFilter" class="filter-select">
          <option value="">All</option>
          <option value="paid">Paid</option>
          <option value="pending">Pending</option>
          <option value="failed">Failed</option>
          <option value="refunded">Refunded</option>
        </select>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Member</th><th>Amount</th><th>Method</th><th>Date</th><th>Status</th><th>Reference</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="p in filtered" :key="p.id">
              <td>{{ p.member_detail?.first_name }} {{ p.member_detail?.last_name }}<br><small>{{ p.member_detail?.email }}</small></td>
              <td><strong class="amount">${{ p.amount }}</strong></td>
              <td><span class="method-badge">{{ p.payment_method_display }}</span></td>
              <td>{{ p.payment_date }}</td>
              <td><span class="badge" :class="p.status">{{ p.status_display }}</span></td>
              <td>{{ p.reference || '—' }}</td>
              <td>
                <button @click="deletePayment(p.id)" class="btn-icon">🗑️</button>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="7" class="empty">No payments found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Record Payment</h3>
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
            <div class="form-group"><label>Amount ($)</label><input v-model="form.amount" type="number" step="0.01" required /></div>
            <div class="form-group">
              <label>Method</label>
              <select v-model="form.payment_method">
                <option value="cash">Cash</option>
                <option value="card">Card</option>
                <option value="bank_transfer">Bank Transfer</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Status</label>
              <select v-model="form.status">
                <option value="paid">Paid</option>
                <option value="pending">Pending</option>
                <option value="failed">Failed</option>
              </select>
            </div>
            <div class="form-group"><label>Reference</label><input v-model="form.reference" placeholder="Optional" /></div>
          </div>
          <div class="form-group"><label>Notes</label><textarea v-model="form.notes" rows="2"></textarea></div>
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
import { paymentsApi, authApi } from '@/services/api'

const payments = ref([])
const members = ref([])
const stats = ref({ monthly_revenue: 0, annual_revenue: 0 })
const search = ref('')
const statusFilter = ref('')
const showModal = ref(false)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return payments.value.filter(p =>
    (p.member_detail?.email?.toLowerCase().includes(s) || `${p.member_detail?.first_name} ${p.member_detail?.last_name}`.toLowerCase().includes(s)) &&
    (!statusFilter.value || p.status === statusFilter.value)
  )
})

async function load() {
  const [ps, ms, st] = await Promise.all([paymentsApi.list(), authApi.members(), paymentsApi.stats()])
  payments.value = ps.data.results || ps.data
  members.value = ms.data.results || ms.data
  stats.value = st.data
}

function openModal() {
  formError.value = ''
  form.value = { member: '', amount: '', payment_method: 'cash', status: 'paid', reference: '', notes: '' }
  showModal.value = true
}

async function save() {
  saving.value = true; formError.value = ''
  try {
    await paymentsApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

async function deletePayment(id) {
  if (!confirm('Delete payment record?')) return
  try { await paymentsApi.delete(id); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #f97316; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.stats-row { display: flex; gap: 16px; }
.mini-stat { background: white; border-radius: 12px; padding: 20px; display: flex; align-items: center; gap: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); flex: 1; border-left: 4px solid; }
.blue { border-color: #3b82f6; } .green { border-color: #22c55e; }
.ms-icon { font-size: 2rem; }
.ms-val { font-size: 1.5rem; font-weight: 700; } .ms-lbl { font-size: 0.8rem; color: #64748b; margin-top: 2px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; flex: 1; max-width: 280px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; } td small { color: #94a3b8; }
.amount { color: #15803d; font-size: 1rem; }
.method-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; background: #f1f5f9; color: #475569; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.paid { background: #dcfce7; color: #15803d; } .pending { background: #fef3c7; color: #92400e; } .failed { background: #fee2e2; color: #991b1b; } .refunded { background: #e0f2fe; color: #0369a1; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 480px; max-height: 90vh; overflow-y: auto; }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-header h3 { font-size: 1.1rem; font-weight: 700; }
.close-btn { background: none; border: none; font-size: 1.2rem; cursor: pointer; color: #94a3b8; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input, .form-group select, .form-group textarea { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; font-family: inherit; }
.form-error { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; background: #fee2e2; padding: 10px; border-radius: 6px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; }
.btn-cancel { padding: 9px 18px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; }
</style>
