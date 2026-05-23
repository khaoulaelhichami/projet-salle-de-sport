<template>
  <div class="dashboard">
    <div class="welcome-banner">
      <div>
        <h2>Good {{ greeting }}, {{ auth.user?.first_name || 'Coach' }}! 👋</h2>
        <p>Here's your coaching overview for today.</p>
      </div>
    </div>

    <div class="stats-grid">
      <div class="stat-card blue">
        <div class="stat-icon">📅</div>
        <div class="stat-body"><div class="stat-value">{{ todayClasses.length }}</div><div class="stat-label">Classes Today</div></div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">📆</div>
        <div class="stat-body"><div class="stat-value">{{ allClasses.length }}</div><div class="stat-label">Total My Classes</div></div>
      </div>
      <div class="stat-card purple">
        <div class="stat-icon">👥</div>
        <div class="stat-body"><div class="stat-value">{{ totalStudents }}</div><div class="stat-label">Total Students</div></div>
      </div>
    </div>

    <div class="content-grid">
      <div class="card">
        <div class="card-header"><h3>Today's Classes</h3></div>
        <div v-if="todayClasses.length === 0" class="empty-state">No classes scheduled today.</div>
        <div v-for="cls in todayClasses" :key="cls.id" class="class-item">
          <div class="class-time">
            <div class="time">{{ cls.start_time }}</div>
            <div class="duration">{{ cls.end_time }}</div>
          </div>
          <div class="class-info">
            <div class="class-title">{{ cls.title }}</div>
            <div class="class-meta">
              <span class="cat-badge" :class="cls.category">{{ cls.category_display }}</span>
              <span>{{ cls.reservation_count }}/{{ cls.capacity }} enrolled</span>
            </div>
          </div>
          <div class="class-spots" :class="{ full: cls.spots_remaining === 0 }">
            {{ cls.spots_remaining === 0 ? 'Full' : cls.spots_remaining + ' spots' }}
          </div>
        </div>
      </div>

      <div class="card">
        <div class="card-header"><h3>Upcoming Classes</h3></div>
        <div v-if="upcomingClasses.length === 0" class="empty-state">No upcoming classes.</div>
        <div v-for="cls in upcomingClasses.slice(0, 5)" :key="cls.id" class="class-item">
          <div class="class-date-badge">
            <div class="day">{{ dayNum(cls.date) }}</div>
            <div class="mon">{{ monthName(cls.date) }}</div>
          </div>
          <div class="class-info">
            <div class="class-title">{{ cls.title }}</div>
            <div class="class-meta">{{ cls.start_time }} - {{ cls.end_time }}</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { classesApi } from '@/services/api'

const auth = useAuthStore()
const allClasses = ref([])

const greeting = computed(() => {
  const h = new Date().getHours()
  if (h < 12) return 'morning'
  if (h < 17) return 'afternoon'
  return 'evening'
})

const today = new Date().toISOString().split('T')[0]
const todayClasses = computed(() => allClasses.value.filter(c => c.date === today))
const upcomingClasses = computed(() => allClasses.value.filter(c => c.date > today))
const totalStudents = computed(() => allClasses.value.reduce((a, c) => a + (c.reservation_count || 0), 0))

function dayNum(d) { return new Date(d).getDate() }
function monthName(d) { return new Date(d).toLocaleString('default', { month: 'short' }) }

onMounted(async () => {
  try {
    const { data } = await classesApi.myClasses()
    allClasses.value = data.results || data
  } catch {}
})
</script>

<style scoped>
.dashboard { display: flex; flex-direction: column; gap: 24px; }
.welcome-banner {
  background: linear-gradient(135deg, #7c3aed, #4f46e5);
  border-radius: 16px; padding: 24px 28px; color: white;
}
.welcome-banner h2 { font-size: 1.5rem; font-weight: 700; }
.welcome-banner p { color: rgba(255,255,255,0.8); margin-top: 4px; }
.stats-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.stat-card { background: white; border-radius: 12px; padding: 20px; display: flex; align-items: center; gap: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); border-left: 4px solid; }
.blue { border-color: #3b82f6; } .green { border-color: #22c55e; } .purple { border-color: #a855f7; }
.stat-icon { font-size: 1.8rem; }
.stat-value { font-size: 1.75rem; font-weight: 700; color: #0f172a; }
.stat-label { font-size: 0.8rem; color: #64748b; }
.content-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.card-header { margin-bottom: 16px; }
.card-header h3 { font-size: 1rem; font-weight: 600; color: #1e293b; }
.empty-state { text-align: center; color: #94a3b8; padding: 30px; font-size: 0.9rem; }
.class-item { display: flex; align-items: center; gap: 12px; padding: 12px; border-radius: 10px; background: #f8fafc; margin-bottom: 8px; }
.class-time { text-align: center; min-width: 55px; }
.time { font-weight: 700; font-size: 0.9rem; color: #1e293b; }
.duration { font-size: 0.75rem; color: #64748b; }
.class-info { flex: 1; }
.class-title { font-weight: 600; font-size: 0.9rem; color: #1e293b; }
.class-meta { display: flex; gap: 8px; margin-top: 4px; align-items: center; font-size: 0.75rem; color: #64748b; }
.cat-badge { padding: 2px 8px; border-radius: 20px; font-size: 0.7rem; font-weight: 600; background: #e0f2fe; color: #0369a1; }
.yoga { background: #f3e8ff; color: #6b21a8; } .cardio { background: #fee2e2; color: #991b1b; } .crossfit { background: #ffedd5; color: #9a3412; } .zumba { background: #fce7f3; color: #831843; } .fitness { background: #dbeafe; color: #1e40af; } .musculation { background: #dcfce7; color: #14532d; }
.class-spots { font-size: 0.75rem; font-weight: 600; color: #22c55e; }
.class-spots.full { color: #ef4444; }
.class-date-badge { text-align: center; background: #eff6ff; border-radius: 8px; padding: 6px 10px; min-width: 44px; }
.day { font-weight: 700; font-size: 1.1rem; color: #1d4ed8; }
.mon { font-size: 0.65rem; color: #64748b; text-transform: uppercase; }
@media (max-width: 768px) { .stats-grid { grid-template-columns: 1fr 1fr; } .content-grid { grid-template-columns: 1fr; } }
</style>
