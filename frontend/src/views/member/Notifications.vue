<template>
  <div class="page">
    <div class="page-header">
      <h2>Notifications</h2>
      <button v-if="unread > 0" @click="markAllRead" class="btn-mark-all">Mark all read</button>
    </div>
    <div class="card">
      <div v-if="notifications.length === 0" class="empty">No notifications yet.</div>
      <div v-for="n in notifications" :key="n.id" class="notif-item" :class="{ unread: !n.is_read }">
        <div class="notif-icon-wrap" :class="n.notification_type">{{ typeIcon(n.notification_type) }}</div>
        <div class="notif-content">
          <div class="notif-top">
            <span class="notif-title">{{ n.title }}</span>
            <span v-if="!n.is_read" class="unread-dot"></span>
          </div>
          <p class="notif-msg">{{ n.message }}</p>
          <div class="notif-meta">
            <span>{{ formatDate(n.created_at) }}</span>
            <span class="notif-type-badge">{{ n.notification_type_display }}</span>
          </div>
        </div>
        <button v-if="!n.is_read" @click="markRead(n)" class="read-btn">✓</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { notificationsApi } from '@/services/api'

const notifications = ref([])
const unread = computed(() => notifications.value.filter(n => !n.is_read).length)
const typeIcons = { membership_expiry: '⏰', new_class: '📅', payment_confirmation: '💳', general: '📢', maintenance: '🔧' }
function typeIcon(t) { return typeIcons[t] || '📢' }
function formatDate(d) { return new Date(d).toLocaleDateString() + ' ' + new Date(d).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' }) }

async function load() {
  try {
    const { data } = await notificationsApi.list()
    notifications.value = data.results || data
  } catch {}
}

async function markRead(n) {
  try { await notificationsApi.markRead(n.id); n.is_read = true } catch {}
}

async function markAllRead() {
  try { await notificationsApi.markAllRead(); await load() } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header { display: flex; justify-content: space-between; align-items: center; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.btn-mark-all { padding: 8px 16px; background: #f1f5f9; border: none; border-radius: 8px; cursor: pointer; font-size: 0.875rem; font-weight: 500; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.notif-item {
  display: flex; gap: 14px; padding: 16px; border-radius: 10px;
  margin-bottom: 8px; background: #f8fafc; transition: background .15s;
  align-items: flex-start;
}
.notif-item.unread { background: #eff6ff; border-left: 3px solid #3b82f6; }
.notif-icon-wrap {
  width: 44px; height: 44px; border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.2rem; flex-shrink: 0; background: #e2e8f0;
}
.membership_expiry { background: #fef3c7; }
.new_class { background: #dbeafe; }
.payment_confirmation { background: #dcfce7; }
.maintenance { background: #ffedd5; }
.notif-content { flex: 1; }
.notif-top { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.notif-title { font-weight: 600; font-size: 0.9rem; color: #1e293b; }
.unread-dot { width: 8px; height: 8px; border-radius: 50%; background: #3b82f6; flex-shrink: 0; }
.notif-msg { font-size: 0.85rem; color: #475569; margin-bottom: 8px; }
.notif-meta { display: flex; gap: 12px; font-size: 0.75rem; color: #94a3b8; align-items: center; }
.notif-type-badge { padding: 2px 8px; border-radius: 20px; background: #f1f5f9; color: #475569; font-size: 0.7rem; font-weight: 600; }
.read-btn { background: #dcfce7; border: none; border-radius: 6px; color: #15803d; cursor: pointer; padding: 6px 10px; font-weight: 700; flex-shrink: 0; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
