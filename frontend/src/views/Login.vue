<template>
  <div class="auth-page">
    <div class="auth-left">
      <div class="brand">
        <div class="brand-icon">💪</div>
        <h1>GymVue</h1>
        <p>Professional Gym Management System</p>
      </div>
      <div class="features">
        <div class="feature"><span>📊</span> Multi-role dashboards</div>
        <div class="feature"><span>🎫</span> Membership management</div>
        <div class="feature"><span>📅</span> Class scheduling</div>
        <div class="feature"><span>💳</span> Payment tracking</div>
      </div>
    </div>
    <div class="auth-right">
      <div class="auth-card">
        <div class="auth-header">
          <h2>Welcome back</h2>
          <p>Sign in to your account</p>
        </div>
        <div class="demo-accounts">
          <p>Quick login (demo accounts):</p>
          <div class="demo-row">
            <button @click="fillDemo('admin@gymvue.com','admin123')" class="demo-btn admin-btn">Admin</button>
            <button @click="fillDemo('coach@gymvue.com','coach123')" class="demo-btn coach-btn">Coach</button>
            <button @click="fillDemo('member@gymvue.com','member123')" class="demo-btn member-btn">Member</button>
          </div>
        </div>
        <form @submit.prevent="handleLogin">
          <div class="form-group">
            <label>Email</label>
            <input v-model="form.email" type="email" placeholder="your@email.com" required />
          </div>
          <div class="form-group">
            <label>Password</label>
            <input v-model="form.password" type="password" placeholder="••••••••" required />
          </div>
          <div v-if="error" class="error-msg">{{ error }}</div>
          <button type="submit" class="submit-btn" :disabled="loading">
            {{ loading ? 'Signing in...' : 'Sign In' }}
          </button>
        </form>
        <p class="auth-link">No account? <RouterLink to="/register">Register here</RouterLink></p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()
const form = ref({ email: '', password: '' })
const loading = ref(false)
const error = ref('')

function fillDemo(email, pass) { form.value.email = email; form.value.password = pass }

async function handleLogin() {
  loading.value = true; error.value = ''
  try {
    const data = await auth.login(form.value)
    const redirect = route.query.redirect
    if (redirect) { router.push(redirect); return }
    const role = data.user?.role
    if (role === 'admin') router.push('/admin/dashboard')
    else if (role === 'coach') router.push('/coach/dashboard')
    else router.push('/member/dashboard')
  } catch (e) {
    error.value = e.response?.data?.detail || 'Invalid email or password.'
  } finally { loading.value = false }
}
</script>

<style scoped>
.auth-page { display: flex; min-height: 100vh; }
.auth-left {
  flex: 1; background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 100%);
  display: flex; flex-direction: column; justify-content: center; align-items: center;
  padding: 60px 40px; color: white;
}
.brand { text-align: center; margin-bottom: 48px; }
.brand-icon { font-size: 4rem; margin-bottom: 16px; }
.brand h1 { font-size: 2.5rem; font-weight: 800; color: #38bdf8; }
.brand p { color: #94a3b8; margin-top: 8px; font-size: 1.1rem; }
.features { display: flex; flex-direction: column; gap: 16px; width: 100%; max-width: 320px; }
.feature {
  display: flex; align-items: center; gap: 12px; padding: 12px 20px;
  background: rgba(255,255,255,0.05); border-radius: 10px; font-size: 0.95rem; color: #cbd5e1;
}
.auth-right { width: 480px; display: flex; align-items: center; justify-content: center; padding: 40px 32px; background: #f8fafc; }
.auth-card { width: 100%; max-width: 400px; }
.auth-header { margin-bottom: 24px; }
.auth-header h2 { font-size: 1.75rem; font-weight: 700; color: #0f172a; }
.auth-header p { color: #64748b; margin-top: 4px; }
.demo-accounts { background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 10px; padding: 14px; margin-bottom: 24px; }
.demo-accounts p { font-size: 0.8rem; color: #64748b; margin-bottom: 10px; font-weight: 500; }
.demo-row { display: flex; gap: 8px; }
.demo-btn { flex: 1; padding: 8px; border: none; border-radius: 6px; cursor: pointer; font-size: 0.8rem; font-weight: 600; transition: all .15s; }
.admin-btn { background: #fef3c7; color: #92400e; } .admin-btn:hover { background: #fcd34d; }
.coach-btn { background: #dcfce7; color: #14532d; } .coach-btn:hover { background: #86efac; }
.member-btn { background: #dbeafe; color: #1e3a8a; } .member-btn:hover { background: #93c5fd; }
.form-group { margin-bottom: 18px; }
.form-group label { display: block; font-size: 0.875rem; font-weight: 500; color: #374151; margin-bottom: 6px; }
.form-group input { width: 100%; padding: 11px 14px; border: 1px solid #d1d5db; border-radius: 8px; font-size: 0.95rem; outline: none; background: white; transition: border-color .15s; }
.form-group input:focus { border-color: #3b82f6; box-shadow: 0 0 0 3px rgba(59,130,246,.15); }
.error-msg { color: #ef4444; font-size: 0.85rem; margin-bottom: 12px; padding: 10px; background: #fee2e2; border-radius: 6px; }
.submit-btn { width: 100%; padding: 12px; background: linear-gradient(135deg, #3b82f6, #1d4ed8); color: white; border: none; border-radius: 8px; font-size: 1rem; font-weight: 600; cursor: pointer; transition: opacity .15s; }
.submit-btn:hover { opacity: 0.9; } .submit-btn:disabled { opacity: 0.6; cursor: not-allowed; }
.auth-link { text-align: center; margin-top: 20px; font-size: 0.875rem; color: #64748b; }
.auth-link a { color: #3b82f6; font-weight: 500; }
@media (max-width: 768px) { .auth-left { display: none; } .auth-right { width: 100%; } }
</style>
