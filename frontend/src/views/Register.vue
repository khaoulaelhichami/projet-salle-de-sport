<template>
  <div class="auth-page">
    <div class="auth-left">
      <div class="brand">
        <div class="brand-icon">💪</div>
        <h1>GymVue</h1>
        <p>Join our fitness community</p>
      </div>
    </div>
    <div class="auth-right">
      <div class="auth-card">
        <div class="auth-header">
          <h2>Create Account</h2>
          <p>Register to get started</p>
        </div>
        <form @submit.prevent="handleRegister">
          <div class="form-row">
            <div class="form-group">
              <label>First Name</label>
              <input v-model="form.first_name" type="text" placeholder="John" />
            </div>
            <div class="form-group">
              <label>Last Name</label>
              <input v-model="form.last_name" type="text" placeholder="Doe" />
            </div>
          </div>
          <div class="form-group">
            <label>Username</label>
            <input v-model="form.username" type="text" placeholder="johndoe" required />
          </div>
          <div class="form-group">
            <label>Email</label>
            <input v-model="form.email" type="email" placeholder="your@email.com" required />
          </div>
          <div class="form-group">
            <label>Phone</label>
            <input v-model="form.phone" type="tel" placeholder="+1 555 0000" />
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>Password</label>
              <input v-model="form.password" type="password" placeholder="Min 8 chars" required />
            </div>
            <div class="form-group">
              <label>Confirm</label>
              <input v-model="form.password2" type="password" placeholder="Repeat" required />
            </div>
          </div>
          <div v-if="errors.length" class="error-msg">
            <div v-for="e in errors" :key="e">{{ e }}</div>
          </div>
          <button type="submit" class="submit-btn" :disabled="loading">
            {{ loading ? 'Creating...' : 'Create Account' }}
          </button>
        </form>
        <p class="auth-link">Already have an account? <RouterLink to="/login">Sign in</RouterLink></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const form = ref({ username: '', email: '', first_name: '', last_name: '', phone: '', password: '', password2: '' })
const loading = ref(false)
const errors = ref([])

async function handleRegister() {
  loading.value = true; errors.value = []
  try {
    const data = await auth.register(form.value)
    const role = data.user?.role
    if (role === 'admin') router.push('/admin/dashboard')
    else if (role === 'coach') router.push('/coach/dashboard')
    else router.push('/member/dashboard')
  } catch (e) {
    const d = e.response?.data
    if (d && typeof d === 'object') {
      const msgs = []
      for (const [k, v] of Object.entries(d)) {
        const arr = Array.isArray(v) ? v : [v]
        arr.forEach(m => msgs.push(`${k}: ${m}`))
      }
      errors.value = msgs
    } else errors.value = ['Registration failed. Please try again.']
  } finally { loading.value = false }
}
</script>

<style scoped>
.auth-page { display: flex; min-height: 100vh; }
.auth-left { flex: 1; background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%); display: flex; flex-direction: column; justify-content: center; align-items: center; padding: 60px 40px; color: white; }
.brand { text-align: center; }
.brand-icon { font-size: 4rem; margin-bottom: 16px; }
.brand h1 { font-size: 2.5rem; font-weight: 800; color: #38bdf8; }
.brand p { color: #94a3b8; margin-top: 8px; }
.auth-right { width: 520px; display: flex; align-items: center; justify-content: center; padding: 40px 32px; background: #f8fafc; }
.auth-card { width: 100%; max-width: 440px; }
.auth-header { margin-bottom: 24px; }
.auth-header h2 { font-size: 1.75rem; font-weight: 700; color: #0f172a; }
.auth-header p { color: #64748b; margin-top: 4px; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; color: #374151; margin-bottom: 6px; }
.form-group input { width: 100%; padding: 10px 14px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.9rem; outline: none; background: white; transition: border-color .15s; }
.form-group input:focus { border-color: #3b82f6; box-shadow: 0 0 0 3px rgba(59,130,246,.15); }
.error-msg { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; padding: 10px; background: #fee2e2; border-radius: 6px; }
.submit-btn { width: 100%; padding: 12px; background: linear-gradient(135deg, #3b82f6, #1d4ed8); color: white; border: none; border-radius: 8px; font-size: 1rem; font-weight: 600; cursor: pointer; }
.submit-btn:disabled { opacity: 0.6; cursor: not-allowed; }
.auth-link { text-align: center; margin-top: 20px; font-size: 0.875rem; color: #64748b; }
.auth-link a { color: #3b82f6; font-weight: 500; }
@media (max-width: 768px) { .auth-left { display: none; } .auth-right { width: 100%; } }
</style>
