<template>
  <div class="page">
    <h2 class="page-title">My Profile</h2>
    <div class="profile-grid">
      <div class="profile-card card">
        <div class="avatar-section">
          <div class="avatar-big">{{ initials }}</div>
          <div class="profile-name">{{ form.first_name }} {{ form.last_name }}</div>
          <div class="profile-email">{{ form.email }}</div>
          <span class="role-badge" :class="auth.userRole">{{ roleLabel }}</span>
        </div>
      </div>

      <div class="card edit-card">
        <div class="card-header"><h3>Edit Profile</h3></div>
        <form @submit.prevent="saveProfile">
          <div class="form-row">
            <div class="form-group"><label>First Name</label><input v-model="form.first_name" /></div>
            <div class="form-group"><label>Last Name</label><input v-model="form.last_name" /></div>
          </div>
          <div class="form-group"><label>Email</label><input v-model="form.email" type="email" /></div>
          <div class="form-group"><label>Phone</label><input v-model="form.phone" /></div>
          <div class="form-group"><label>Address</label><textarea v-model="form.address" rows="2"></textarea></div>
          <div v-if="profileMsg" class="success-msg">{{ profileMsg }}</div>
          <div v-if="profileErr" class="form-error">{{ profileErr }}</div>
          <button type="submit" class="btn-primary" :disabled="saving">{{ saving ? 'Saving...' : 'Save Changes' }}</button>
        </form>
      </div>
    </div>

    <div class="card password-card">
      <div class="card-header"><h3>Change Password</h3></div>
      <form @submit.prevent="changePassword">
        <div class="form-row">
          <div class="form-group"><label>Current Password</label><input v-model="pwForm.old_password" type="password" required /></div>
          <div class="form-group"><label>New Password</label><input v-model="pwForm.new_password" type="password" required /></div>
          <div class="form-group"><label>Confirm New Password</label><input v-model="pwForm.new_password2" type="password" required /></div>
        </div>
        <div v-if="pwMsg" class="success-msg">{{ pwMsg }}</div>
        <div v-if="pwErr" class="form-error">{{ pwErr }}</div>
        <button type="submit" class="btn-secondary" :disabled="changingPw">{{ changingPw ? '...' : 'Update Password' }}</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { authApi } from '@/services/api'

const auth = useAuthStore()
const saving = ref(false)
const changingPw = ref(false)
const profileMsg = ref('')
const profileErr = ref('')
const pwMsg = ref('')
const pwErr = ref('')

const form = ref({ first_name: '', last_name: '', email: '', phone: '', address: '' })
const pwForm = ref({ old_password: '', new_password: '', new_password2: '' })

const initials = computed(() => {
  return ((form.value.first_name?.[0] || '') + (form.value.last_name?.[0] || '')).toUpperCase() || auth.user?.email?.[0].toUpperCase()
})
const roleLabel = computed(() => {
  const r = auth.userRole
  if (r === 'admin') return 'Administrator'
  if (r === 'coach') return 'Coach'
  return 'Member'
})

async function saveProfile() {
  saving.value = true; profileMsg.value = ''; profileErr.value = ''
  try {
    const { data } = await authApi.updateProfile(form.value)
    auth.user = data
    localStorage.setItem('user', JSON.stringify(data))
    profileMsg.value = 'Profile updated successfully!'
    setTimeout(() => profileMsg.value = '', 3000)
  } catch (e) {
    profileErr.value = JSON.stringify(e.response?.data || 'Error updating profile.')
  } finally { saving.value = false }
}

async function changePassword() {
  changingPw.value = true; pwMsg.value = ''; pwErr.value = ''
  try {
    await authApi.changePassword(pwForm.value)
    pwMsg.value = 'Password changed successfully!'
    pwForm.value = { old_password: '', new_password: '', new_password2: '' }
    setTimeout(() => pwMsg.value = '', 3000)
  } catch (e) {
    pwErr.value = JSON.stringify(e.response?.data || 'Error changing password.')
  } finally { changingPw.value = false }
}

onMounted(() => {
  const u = auth.user
  if (u) {
    form.value = { first_name: u.first_name || '', last_name: u.last_name || '', email: u.email || '', phone: u.phone || '', address: u.address || '' }
  }
})
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 24px; }
.page-title { font-size: 1.5rem; font-weight: 700; }
.profile-grid { display: grid; grid-template-columns: 280px 1fr; gap: 20px; }
.card { background: white; border-radius: 12px; padding: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.profile-card { display: flex; align-items: center; justify-content: center; }
.avatar-section { text-align: center; }
.avatar-big {
  width: 90px; height: 90px; background: linear-gradient(135deg, #3b82f6, #6366f1);
  border-radius: 50%; display: flex; align-items: center; justify-content: center;
  color: white; font-size: 2rem; font-weight: 700; margin: 0 auto 16px;
}
.profile-name { font-size: 1.2rem; font-weight: 700; }
.profile-email { color: #64748b; font-size: 0.875rem; margin-top: 4px; }
.role-badge { display: inline-block; margin-top: 12px; padding: 4px 14px; border-radius: 20px; font-size: 0.8rem; font-weight: 600; }
.admin { background: #fef3c7; color: #92400e; }
.coach { background: #f3e8ff; color: #6b21a8; }
.member { background: #dbeafe; color: #1e40af; }
.card-header { margin-bottom: 20px; }
.card-header h3 { font-size: 1rem; font-weight: 600; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; margin-bottom: 6px; }
.form-group input, .form-group textarea { width: 100%; padding: 9px 12px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; font-family: inherit; }
.form-group input:focus, .form-group textarea:focus { border-color: #3b82f6; }
.success-msg { background: #dcfce7; color: #15803d; padding: 10px; border-radius: 6px; font-size: 0.875rem; margin-bottom: 12px; }
.form-error { background: #fee2e2; color: #991b1b; padding: 10px; border-radius: 6px; font-size: 0.875rem; margin-bottom: 12px; }
.btn-primary { padding: 10px 24px; background: #3b82f6; color: white; border: none; border-radius: 8px; font-size: 0.9rem; font-weight: 600; cursor: pointer; }
.btn-secondary { padding: 10px 24px; background: #6366f1; color: white; border: none; border-radius: 8px; font-size: 0.9rem; font-weight: 600; cursor: pointer; }
.password-card .form-row { grid-template-columns: 1fr 1fr 1fr; }
@media (max-width: 768px) { .profile-grid { grid-template-columns: 1fr; } .password-card .form-row { grid-template-columns: 1fr; } }
</style>
