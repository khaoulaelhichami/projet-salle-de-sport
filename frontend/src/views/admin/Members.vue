<template>
  <div class="page">
    <div class="page-header">
      <h2>Members Management</h2>
      <button @click="openModal()" class="btn-primary">+ Add Member</button>
    </div>

    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search members..." class="search-input" />
        <span class="count-badge">{{ filtered.length }} members</span>
      </div>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Member</th><th>Email</th><th>Phone</th><th>Role</th><th>Status</th><th>Actions</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="m in filtered" :key="m.id">
              <td>
                <div class="user-cell">
                  <div class="avatar">{{ initials(m) }}</div>
                  <span>{{ m.first_name }} {{ m.last_name }}</span>
                </div>
              </td>
              <td>{{ m.email }}</td>
              <td>{{ m.phone || '—' }}</td>
              <td><span class="badge" :class="roleBadge(m.role)">{{ m.role }}</span></td>
              <td><span class="badge green">Active</span></td>
              <td>
                <div class="actions">
                  <button @click="openModal(m)" class="btn-icon edit">✏️</button>
                  <button @click="deleteUser(m.id)" class="btn-icon del">🗑️</button>
                </div>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="6" class="empty">No members found.</td></tr>
          </tbody>
        </table>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editing ? 'Edit User' : 'Add Member' }}</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="saveUser">
          <div class="form-row">
            <div class="form-group"><label>First Name</label><input v-model="form.first_name" required /></div>
            <div class="form-group"><label>Last Name</label><input v-model="form.last_name" /></div>
          </div>
          <div class="form-group"><label>Username</label><input v-model="form.username" required /></div>
          <div class="form-group"><label>Email</label><input v-model="form.email" type="email" required /></div>
          <div class="form-group"><label>Phone</label><input v-model="form.phone" /></div>
          <div class="form-group">
            <label>Role</label>
            <select v-model="form.role">
              <option value="member">Member</option>
              <option value="coach">Coach</option>
              <option value="admin">Admin</option>
            </select>
          </div>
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

const users = ref([])
const search = ref('')
const showModal = ref(false)
const editing = ref(null)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return users.value.filter(u =>
    u.email.toLowerCase().includes(s) ||
    `${u.first_name} ${u.last_name}`.toLowerCase().includes(s)
  )
})

function initials(u) {
  return ((u.first_name?.[0] || '') + (u.last_name?.[0] || '')).toUpperCase() || u.email[0].toUpperCase()
}
function roleBadge(r) { return r === 'admin' ? 'yellow' : r === 'coach' ? 'purple' : 'blue' }

async function loadUsers() {
  try {
    const { data } = await authApi.users()
    users.value = data.results || data
  } catch {}
}

function openModal(user = null) {
  editing.value = user
  formError.value = ''
  form.value = user
    ? { first_name: user.first_name, last_name: user.last_name, email: user.email, phone: user.phone, role: user.role, username: user.username }
    : { username: '', first_name: '', last_name: '', email: '', phone: '', role: 'member', password: '', password2: '' }
  showModal.value = true
}

async function saveUser() {
  saving.value = true; formError.value = ''
  try {
    if (editing.value) {
      await authApi.updateUser(editing.value.id, form.value)
    } else {
      await authApi.register(form.value)
    }
    showModal.value = false
    await loadUsers()
  } catch (e) {
    const d = e.response?.data
    formError.value = d ? JSON.stringify(d) : 'Error saving user.'
  } finally { saving.value = false }
}

async function deleteUser(id) {
  if (!confirm('Delete this user?')) return
  try { await authApi.deleteUser(id); await loadUsers() } catch {}
}

onMounted(loadUsers)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; color: #1e293b; }
.btn-primary { padding: 10px 20px; background: #3b82f6; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 0.875rem; }
.btn-primary:hover { background: #2563eb; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; width: 280px; }
.search-input:focus { border-color: #3b82f6; }
.count-badge { font-size: 0.8rem; color: #64748b; }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 14px 12px; font-size: 0.875rem; color: #374151; border-bottom: 1px solid #f8fafc; }
.user-cell { display: flex; align-items: center; gap: 10px; }
.avatar { width: 32px; height: 32px; background: #3b82f6; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: 700; font-size: 0.75rem; flex-shrink: 0; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.green { background: #dcfce7; color: #15803d; }
.blue { background: #dbeafe; color: #1e40af; }
.purple { background: #f3e8ff; color: #6b21a8; }
.yellow { background: #fef3c7; color: #92400e; }
.actions { display: flex; gap: 6px; }
.btn-icon { background: none; border: none; cursor: pointer; font-size: 0.9rem; padding: 4px 6px; border-radius: 6px; }
.btn-icon:hover { background: #f1f5f9; }
.empty { text-align: center; color: #94a3b8; padding: 40px; font-size: 0.9rem; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 500px; max-height: 90vh; overflow-y: auto; box-shadow: 0 20px 60px rgba(0,0,0,0.2); }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; }
.modal-header h3 { font-size: 1.1rem; font-weight: 700; }
.close-btn { background: none; border: none; font-size: 1.2rem; cursor: pointer; color: #94a3b8; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input, .form-group select { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; }
.form-group input:focus, .form-group select:focus { border-color: #3b82f6; }
.form-error { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; background: #fee2e2; padding: 10px; border-radius: 6px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; margin-top: 8px; }
.btn-cancel { padding: 9px 18px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; font-weight: 500; }
</style>
