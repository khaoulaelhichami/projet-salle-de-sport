<template>
  <div class="page">
    <div class="page-header">
      <h2>Coaches Management</h2>
      <button @click="openModal()" class="btn-primary">+ Add Coach</button>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search coaches..." class="search-input" />
        <span class="count-badge">{{ filtered.length }} coaches</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Coach</th><th>Email</th><th>Phone</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="c in filtered" :key="c.id">
              <td>
                <div class="user-cell">
                  <div class="avatar purple-av">{{ initials(c) }}</div>
                  <span>{{ c.first_name }} {{ c.last_name }}</span>
                </div>
              </td>
              <td>{{ c.email }}</td>
              <td>{{ c.phone || '—' }}</td>
              <td><span class="badge green">Active</span></td>
              <td>
                <div class="actions">
                  <button @click="openModal(c)" class="btn-icon">✏️</button>
                  <button @click="deleteCoach(c.id)" class="btn-icon">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="5" class="empty">No coaches found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editing ? 'Edit Coach' : 'Add Coach' }}</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="saveCoach">
          <div class="form-row">
            <div class="form-group"><label>First Name</label><input v-model="form.first_name" required /></div>
            <div class="form-group"><label>Last Name</label><input v-model="form.last_name" /></div>
          </div>
          <div class="form-group"><label>Username</label><input v-model="form.username" required /></div>
          <div class="form-group"><label>Email</label><input v-model="form.email" type="email" required /></div>
          <div class="form-group"><label>Phone</label><input v-model="form.phone" /></div>
          <template v-if="!editing">
            <div class="form-row">
              <div class="form-group"><label>Password</label><input v-model="form.password" type="password" required /></div>
              <div class="form-group"><label>Confirm</label><input v-model="form.password2" type="password" required /></div>
            </div>
          </template>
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
import { authApi } from '@/services/api'

const coaches = ref([])
const search = ref('')
const showModal = ref(false)
const editing = ref(null)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return coaches.value.filter(c =>
    c.email.toLowerCase().includes(s) || `${c.first_name} ${c.last_name}`.toLowerCase().includes(s)
  )
})

function initials(u) {
  return ((u.first_name?.[0] || '') + (u.last_name?.[0] || '')).toUpperCase() || u.email[0].toUpperCase()
}

async function loadCoaches() {
  try {
    const { data } = await authApi.coaches()
    coaches.value = data.results || data
  } catch {}
}

function openModal(coach = null) {
  editing.value = coach; formError.value = ''
  form.value = coach
    ? { first_name: coach.first_name, last_name: coach.last_name, email: coach.email, phone: coach.phone, username: coach.username }
    : { username: '', first_name: '', last_name: '', email: '', phone: '', role: 'coach', password: '', password2: '' }
  showModal.value = true
}

async function saveCoach() {
  saving.value = true; formError.value = ''
  try {
    if (editing.value) {
      await authApi.updateUser(editing.value.id, form.value)
    } else {
      await authApi.register({ ...form.value, role: 'coach' })
    }
    showModal.value = false
    await loadCoaches()
  } catch (e) {
    formError.value = JSON.stringify(e.response?.data || 'Error saving.')
  } finally { saving.value = false }
}

async function deleteCoach(id) {
  if (!confirm('Remove this coach?')) return
  try { await authApi.deleteUser(id); await loadCoaches() } catch {}
}

onMounted(loadCoaches)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #7c3aed; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.btn-primary:hover { background: #6d28d9; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; width: 280px; }
.count-badge { font-size: 0.8rem; color: #64748b; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 14px 12px; font-size: 0.875rem; color: #374151; border-bottom: 1px solid #f8fafc; }
.user-cell { display: flex; align-items: center; gap: 10px; }
.avatar { width: 32px; height: 32px; background: #3b82f6; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: 700; font-size: 0.75rem; }
.purple-av { background: #7c3aed; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; }
.green { background: #dcfce7; color: #15803d; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; padding: 4px 6px; border-radius: 6px; font-size: 0.9rem; }
.btn-icon:hover { background: #f1f5f9; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 500px; max-height: 90vh; overflow-y: auto; }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.modal-header h3 { font-size: 1.1rem; font-weight: 700; }
.close-btn { background: none; border: none; font-size: 1.2rem; cursor: pointer; color: #94a3b8; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; }
.form-error { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; background: #fee2e2; padding: 10px; border-radius: 6px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; }
.btn-cancel { padding: 9px 18px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; }
</style>
