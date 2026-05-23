<template>
  <div class="page">
    <div class="page-header">
      <h2>Classes Management</h2>
      <button @click="openModal()" class="btn-primary">+ New Class</button>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search classes..." class="search-input" />
        <select v-model="catFilter" class="filter-select">
          <option value="">All Categories</option>
          <option v-for="c in categories" :key="c.value" :value="c.value">{{ c.label }}</option>
        </select>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Class</th><th>Category</th><th>Coach</th><th>Date</th><th>Time</th><th>Capacity</th><th>Booked</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="cls in filtered" :key="cls.id">
              <td><strong>{{ cls.title }}</strong></td>
              <td><span class="cat-badge" :class="cls.category">{{ cls.category_display }}</span></td>
              <td>{{ cls.coach_detail?.first_name }} {{ cls.coach_detail?.last_name }}</td>
              <td>{{ cls.date }}</td>
              <td>{{ cls.start_time }} - {{ cls.end_time }}</td>
              <td>{{ cls.capacity }}</td>
              <td>{{ cls.reservation_count }}/{{ cls.capacity }}</td>
              <td>
                <div class="actions">
                  <button @click="openModal(cls)" class="btn-icon">✏️</button>
                  <button @click="deleteClass(cls.id)" class="btn-icon">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="8" class="empty">No classes found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editing ? 'Edit Class' : 'New Class' }}</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="saveClass">
          <div class="form-group"><label>Title</label><input v-model="form.title" required /></div>
          <div class="form-row">
            <div class="form-group">
              <label>Category</label>
              <select v-model="form.category">
                <option v-for="c in categories" :key="c.value" :value="c.value">{{ c.label }}</option>
              </select>
            </div>
            <div class="form-group">
              <label>Coach</label>
              <select v-model="form.coach">
                <option v-for="c in coaches" :key="c.id" :value="c.id">{{ c.first_name }} {{ c.last_name }}</option>
              </select>
            </div>
          </div>
          <div class="form-group"><label>Description</label><textarea v-model="form.description" rows="2"></textarea></div>
          <div class="form-row">
            <div class="form-group"><label>Date</label><input v-model="form.date" type="date" required /></div>
            <div class="form-group"><label>Capacity</label><input v-model="form.capacity" type="number" min="1" required /></div>
          </div>
          <div class="form-row">
            <div class="form-group"><label>Start Time</label><input v-model="form.start_time" type="time" required /></div>
            <div class="form-group"><label>End Time</label><input v-model="form.end_time" type="time" required /></div>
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
import { classesApi, authApi } from '@/services/api'

const classes = ref([])
const coaches = ref([])
const search = ref('')
const catFilter = ref('')
const showModal = ref(false)
const editing = ref(null)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const categories = [
  { value: 'fitness', label: 'Fitness' },
  { value: 'musculation', label: 'Musculation' },
  { value: 'yoga', label: 'Yoga' },
  { value: 'cardio', label: 'Cardio' },
  { value: 'crossfit', label: 'CrossFit' },
  { value: 'zumba', label: 'Zumba' },
  { value: 'other', label: 'Other' },
]

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return classes.value.filter(c =>
    c.title.toLowerCase().includes(s) &&
    (catFilter.value === '' || c.category === catFilter.value)
  )
})

async function load() {
  const [cls, coa] = await Promise.all([classesApi.list(), authApi.coaches()])
  classes.value = cls.data.results || cls.data
  coaches.value = coa.data.results || coa.data
}

function openModal(cls = null) {
  editing.value = cls; formError.value = ''
  form.value = cls
    ? { title: cls.title, category: cls.category, coach: cls.coach, description: cls.description, date: cls.date, start_time: cls.start_time, end_time: cls.end_time, capacity: cls.capacity }
    : { title: '', category: 'fitness', coach: '', description: '', date: '', start_time: '', end_time: '', capacity: 20 }
  showModal.value = true
}

async function saveClass() {
  saving.value = true; formError.value = ''
  try {
    if (editing.value) await classesApi.update(editing.value.id, form.value)
    else await classesApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

async function deleteClass(id) {
  if (!confirm('Delete this class?')) return
  try { await classesApi.delete(id); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #3b82f6; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; align-items: center; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; flex: 1; max-width: 280px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.cat-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; background: #f1f5f9; color: #475569; }
.yoga { background: #f3e8ff; color: #6b21a8; } .cardio { background: #fee2e2; color: #991b1b; } .crossfit { background: #ffedd5; color: #9a3412; } .zumba { background: #fce7f3; color: #831843; } .fitness { background: #dbeafe; color: #1e40af; } .musculation { background: #dcfce7; color: #14532d; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; }
.btn-icon:hover { background: #f1f5f9; }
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
