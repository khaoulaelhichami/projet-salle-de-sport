<template>
  <div class="page">
    <div class="page-header">
      <h2>Equipment Management</h2>
      <button @click="openModal()" class="btn-primary">+ Add Equipment</button>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search equipment..." class="search-input" />
        <select v-model="condFilter" class="filter-select">
          <option value="">All Conditions</option>
          <option value="excellent">Excellent</option>
          <option value="good">Good</option>
          <option value="fair">Fair</option>
          <option value="poor">Poor</option>
          <option value="out_of_service">Out of Service</option>
        </select>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Equipment</th><th>Qty</th><th>Condition</th><th>Location</th><th>Last Maintenance</th><th>Next Due</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="e in filtered" :key="e.id">
              <td><strong>{{ e.name }}</strong><br><small>{{ e.serial_number || 'No serial' }}</small></td>
              <td>{{ e.quantity }}</td>
              <td><span class="cond-badge" :class="e.condition">{{ e.condition_display }}</span></td>
              <td>{{ e.location || '—' }}</td>
              <td>{{ e.maintenance_date || '—' }}</td>
              <td :class="{ overdue: isOverdue(e.next_maintenance) }">{{ e.next_maintenance || '—' }}</td>
              <td>
                <div class="actions">
                  <button @click="openModal(e)" class="btn-icon">✏️</button>
                  <button @click="deleteEquip(e.id)" class="btn-icon">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="7" class="empty">No equipment found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editing ? 'Edit Equipment' : 'Add Equipment' }}</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="save">
          <div class="form-group"><label>Name</label><input v-model="form.name" required /></div>
          <div class="form-row">
            <div class="form-group"><label>Quantity</label><input v-model="form.quantity" type="number" min="1" required /></div>
            <div class="form-group">
              <label>Condition</label>
              <select v-model="form.condition">
                <option value="excellent">Excellent</option>
                <option value="good">Good</option>
                <option value="fair">Fair</option>
                <option value="poor">Poor</option>
                <option value="out_of_service">Out of Service</option>
              </select>
            </div>
          </div>
          <div class="form-row">
            <div class="form-group"><label>Location</label><input v-model="form.location" /></div>
            <div class="form-group"><label>Serial Number</label><input v-model="form.serial_number" /></div>
          </div>
          <div class="form-row">
            <div class="form-group"><label>Last Maintenance</label><input v-model="form.maintenance_date" type="date" /></div>
            <div class="form-group"><label>Next Maintenance</label><input v-model="form.next_maintenance" type="date" /></div>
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
import { equipmentsApi } from '@/services/api'

const equips = ref([])
const search = ref('')
const condFilter = ref('')
const showModal = ref(false)
const editing = ref(null)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return equips.value.filter(e =>
    e.name.toLowerCase().includes(s) &&
    (!condFilter.value || e.condition === condFilter.value)
  )
})

function isOverdue(date) {
  if (!date) return false
  return new Date(date) < new Date()
}

async function load() {
  try {
    const { data } = await equipmentsApi.list()
    equips.value = data.results || data
  } catch {}
}

function openModal(e = null) {
  editing.value = e; formError.value = ''
  form.value = e
    ? { name: e.name, quantity: e.quantity, condition: e.condition, location: e.location, serial_number: e.serial_number, maintenance_date: e.maintenance_date, next_maintenance: e.next_maintenance, notes: e.notes, description: e.description }
    : { name: '', quantity: 1, condition: 'good', location: '', serial_number: '', maintenance_date: null, next_maintenance: null, notes: '', description: '' }
  showModal.value = true
}

async function save() {
  saving.value = true; formError.value = ''
  try {
    if (editing.value) await equipmentsApi.update(editing.value.id, form.value)
    else await equipmentsApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

async function deleteEquip(id) {
  if (!confirm('Delete equipment?')) return
  try { await equipmentsApi.delete(id); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #f97316; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; flex: 1; max-width: 280px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; } td small { color: #94a3b8; }
.cond-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.excellent { background: #dcfce7; color: #15803d; } .good { background: #dbeafe; color: #1e40af; } .fair { background: #fef3c7; color: #92400e; } .poor { background: #fee2e2; color: #991b1b; } .out_of_service { background: #f3f4f6; color: #374151; }
.overdue { color: #ef4444; font-weight: 600; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 520px; max-height: 90vh; overflow-y: auto; }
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
