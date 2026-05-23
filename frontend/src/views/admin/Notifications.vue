<template>
  <div class="page">
    <div class="page-header">
      <h2>Notifications</h2>
      <button @click="openModal()" class="btn-primary">+ Send Notification</button>
    </div>
    <div class="card">
      <div class="notif-list">
        <div v-for="n in notifications" :key="n.id" class="notif-item" :class="{ unread: !n.is_read }">
          <div class="notif-icon" :class="n.notification_type">{{ typeIcon(n.notification_type) }}</div>
          <div class="notif-content">
            <div class="notif-title">{{ n.title }}</div>
            <div class="notif-msg">{{ n.message }}</div>
            <div class="notif-meta">
              <span class="notif-user">{{ n.user }}</span>
              <span>{{ formatDate(n.created_at) }}</span>
              <span class="badge" :class="n.is_read ? 'read' : 'unread-badge'">{{ n.is_read ? 'Read' : 'Unread' }}</span>
            </div>
          </div>
        </div>
        <div v-if="notifications.length === 0" class="empty">No notifications yet.</div>
      </div>
    </div>

    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>Send Notification</h3>
          <button @click="showModal = false" class="close-btn">✕</button>
        </div>
        <form @submit.prevent="save">
          <div class="form-group">
            <label>User ID (recipient)</label>
            <select v-model="form.user">
              <option v-for="u in users" :key="u.id" :value="u.id">{{ u.first_name }} {{ u.last_name }} ({{ u.role }})</option>
            </select>
          </div>
          <div class="form-group">
            <label>Type</label>
            <select v-model="form.notification_type">
              <option value="general">General</option>
              <option value="membership_expiry">Membership Expiry</option>
              <option value="new_class">New Class</option>
              <option value="payment_confirmation">Payment Confirmation</option>
              <option value="maintenance">Maintenance Alert</option>
            </select>
          </div>
          <div class="form-group"><label>Title</label><input v-model="form.title" required /></div>
          <div class="form-group"><label>Message</label><textarea v-model="form.message" rows="3" required></textarea></div>
          <div v-if="formError" class="form-error">{{ formError }}</div>
          <div class="modal-footer">
            <button type="button" @click="showModal = false" class="btn-cancel">Cancel</button>
            <button type="submit" class="btn-primary" :disabled="saving">{{ saving ? 'Sending...' : 'Send' }}</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { notificationsApi, authApi } from '@/services/api'

const notifications = ref([])
const users = ref([])
const showModal = ref(false)
const saving = ref(false)
const formError = ref('')
const form = ref({})

const typeIcons = { membership_expiry: '⏰', new_class: '📅', payment_confirmation: '💳', general: '📢', maintenance: '🔧' }
function typeIcon(t) { return typeIcons[t] || '📢' }
function formatDate(d) { return new Date(d).toLocaleString() }

async function load() {
  const [ns, us] = await Promise.all([notificationsApi.list(), authApi.users()])
  notifications.value = ns.data.results || ns.data
  users.value = us.data.results || us.data
}

function openModal() {
  formError.value = ''
  form.value = { user: '', notification_type: 'general', title: '', message: '' }
  showModal.value = true
}

async function save() {
  saving.value = true; formError.value = ''
  try {
    await notificationsApi.create(form.value)
    showModal.value = false; await load()
  } catch (e) { formError.value = JSON.stringify(e.response?.data || 'Error') } finally { saving.value = false }
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-primary { padding: 10px 20px; background: #6366f1; color: white; border: none; border-radius: 8px; cursor: pointer; font-weight: 600; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.notif-list { display: flex; flex-direction: column; gap: 1px; }
.notif-item {
  display: flex; gap: 16px; padding: 16px; border-radius: 10px;
  background: #f8fafc; margin-bottom: 8px; transition: background .15s;
}
.notif-item.unread { background: #eff6ff; border-left: 3px solid #3b82f6; }
.notif-icon {
  width: 44px; height: 44px; border-radius: 10px; display: flex; align-items: center; justify-content: center;
  font-size: 1.2rem; flex-shrink: 0; background: #e2e8f0;
}
.notif-content { flex: 1; }
.notif-title { font-weight: 600; color: #1e293b; margin-bottom: 4px; }
.notif-msg { font-size: 0.875rem; color: #475569; margin-bottom: 8px; }
.notif-meta { display: flex; gap: 12px; font-size: 0.75rem; color: #94a3b8; align-items: center; }
.notif-user { font-weight: 500; color: #64748b; }
.badge { padding: 2px 8px; border-radius: 20px; font-size: 0.7rem; font-weight: 600; }
.read { background: #f1f5f9; color: #64748b; }
.unread-badge { background: #dbeafe; color: #1e40af; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.4); display: flex; align-items: center; justify-content: center; z-index: 200; }
.modal { background: white; border-radius: 16px; padding: 28px; width: 480px; }
.modal-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
.modal-header h3 { font-size: 1.1rem; font-weight: 700; }
.close-btn { background: none; border: none; font-size: 1.2rem; cursor: pointer; color: #94a3b8; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input, .form-group select, .form-group textarea { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; font-family: inherit; }
.form-error { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; background: #fee2e2; padding: 10px; border-radius: 6px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; }
.btn-cancel { padding: 9px 18px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; }
</style>
