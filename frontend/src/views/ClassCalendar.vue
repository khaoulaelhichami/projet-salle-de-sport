<template>
  <div class="page">
    <div class="page-header">
      <h2>📆 Class Calendar</h2>
      <div class="week-nav">
        <button @click="prevWeek" class="nav-btn">‹ Prev</button>
        <span class="week-label">{{ weekLabel }}</span>
        <button @click="nextWeek" class="nav-btn">Next ›</button>
        <button @click="goToday" class="nav-btn today-btn">Today</button>
      </div>
    </div>

    <div class="legend">
      <span v-for="cat in categories" :key="cat.value" class="legend-item">
        <span class="legend-dot" :style="{ background: cat.color }"></span>
        {{ cat.label }}
      </span>
    </div>

    <div class="calendar-grid">
      <div v-for="day in weekDays" :key="day.iso" class="day-column">
        <div class="day-header" :class="{ today: day.isToday }">
          <div class="day-name">{{ day.name }}</div>
          <div class="day-date">{{ day.dateNum }}</div>
        </div>
        <div class="day-body">
          <div
            v-for="cls in classesForDay(day.iso)"
            :key="cls.id"
            class="class-card"
            :style="{ borderLeftColor: catColor(cls.category), background: catBg(cls.category) }"
            @click="openDetail(cls)"
          >
            <div class="class-time">{{ fmt(cls.start_time) }} – {{ fmt(cls.end_time) }}</div>
            <div class="class-title">{{ cls.title }}</div>
            <div class="class-meta">
              <span class="cat-dot" :style="{ background: catColor(cls.category) }"></span>
              {{ cls.category_display }}
            </div>
            <div class="class-spots" :class="{ full: cls.spots_remaining === 0 }">
              {{ cls.spots_remaining === 0 ? 'Full' : `${cls.spots_remaining} spots left` }}
            </div>
            <div class="class-coach" v-if="cls.coach_detail">
              🏋️ {{ cls.coach_detail.first_name }} {{ cls.coach_detail.last_name }}
            </div>
          </div>
          <div v-if="classesForDay(day.iso).length === 0" class="empty-day">No classes</div>
        </div>
      </div>
    </div>

    <div v-if="selected" class="modal-overlay" @click.self="selected = null">
      <div class="modal">
        <div class="modal-top" :style="{ background: catColor(selected.category) }">
          <div class="modal-cat">{{ selected.category_display }}</div>
          <button class="close-btn" @click="selected = null">✕</button>
        </div>
        <div class="modal-body">
          <h3>{{ selected.title }}</h3>
          <p class="modal-desc" v-if="selected.description">{{ selected.description }}</p>
          <div class="modal-info">
            <div class="info-row"><span>📅 Date</span><strong>{{ selected.date }}</strong></div>
            <div class="info-row"><span>⏰ Time</span><strong>{{ fmt(selected.start_time) }} – {{ fmt(selected.end_time) }}</strong></div>
            <div class="info-row" v-if="selected.coach_detail">
              <span>🏋️ Coach</span>
              <strong>{{ selected.coach_detail.first_name }} {{ selected.coach_detail.last_name }}</strong>
            </div>
            <div class="info-row"><span>👥 Capacity</span><strong>{{ selected.capacity }}</strong></div>
            <div class="info-row">
              <span>✅ Available</span>
              <strong :class="{ red: selected.spots_remaining === 0 }">
                {{ selected.spots_remaining === 0 ? 'Full' : selected.spots_remaining + ' spots' }}
              </strong>
            </div>
          </div>
          <button
            v-if="auth.isMember && selected.spots_remaining > 0"
            class="reserve-btn"
            :disabled="reserving"
            @click="reserve(selected)"
          >
            {{ reserving ? 'Booking…' : 'Reserve Spot' }}
          </button>
          <div v-if="reserveMsg" class="reserve-msg" :class="{ error: reserveError }">{{ reserveMsg }}</div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { classesApi } from '@/services/api'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const allClasses = ref([])
const selected = ref(null)
const reserving = ref(false)
const reserveMsg = ref('')
const reserveError = ref(false)

const weekOffset = ref(0)

const categories = [
  { value: 'fitness',      label: 'Fitness',      color: '#3b82f6', bg: '#eff6ff' },
  { value: 'musculation',  label: 'Musculation',  color: '#22c55e', bg: '#f0fdf4' },
  { value: 'yoga',         label: 'Yoga',         color: '#a855f7', bg: '#faf5ff' },
  { value: 'cardio',       label: 'Cardio',       color: '#ef4444', bg: '#fff1f2' },
  { value: 'crossfit',     label: 'CrossFit',     color: '#f97316', bg: '#fff7ed' },
  { value: 'zumba',        label: 'Zumba',        color: '#ec4899', bg: '#fdf2f8' },
  { value: 'other',        label: 'Other',        color: '#64748b', bg: '#f8fafc' },
]

function catColor(cat) {
  return categories.find(c => c.value === cat)?.color ?? '#64748b'
}
function catBg(cat) {
  return categories.find(c => c.value === cat)?.bg ?? '#f8fafc'
}

function fmt(t) {
  if (!t) return ''
  const [h, m] = t.split(':')
  const hour = parseInt(h)
  return `${hour > 12 ? hour - 12 : hour || 12}:${m} ${hour >= 12 ? 'PM' : 'AM'}`
}

const weekDays = computed(() => {
  const today = new Date()
  const monday = new Date(today)
  const dayOfWeek = today.getDay() === 0 ? 6 : today.getDay() - 1
  monday.setDate(today.getDate() - dayOfWeek + weekOffset.value * 7)

  const names = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
  return names.map((name, i) => {
    const d = new Date(monday)
    d.setDate(monday.getDate() + i)
    const iso = d.toISOString().slice(0, 10)
    const todayIso = new Date().toISOString().slice(0, 10)
    return {
      name,
      iso,
      dateNum: d.getDate(),
      isToday: iso === todayIso,
    }
  })
})

const weekLabel = computed(() => {
  const start = weekDays.value[0]
  const end = weekDays.value[6]
  const s = new Date(start.iso)
  const e = new Date(end.iso)
  const opts = { month: 'short', day: 'numeric' }
  return `${s.toLocaleDateString('en-US', opts)} – ${e.toLocaleDateString('en-US', { ...opts, year: 'numeric' })}`
})

function classesForDay(iso) {
  return allClasses.value.filter(c => c.date === iso).sort((a, b) => a.start_time.localeCompare(b.start_time))
}

function prevWeek() { weekOffset.value-- }
function nextWeek() { weekOffset.value++ }
function goToday()  { weekOffset.value = 0 }

function openDetail(cls) {
  selected.value = cls
  reserveMsg.value = ''
  reserveError.value = false
}

async function reserve(cls) {
  reserving.value = true
  reserveMsg.value = ''
  reserveError.value = false
  try {
    await classesApi.reserve({ gym_class: cls.id })
    reserveMsg.value = 'Spot reserved successfully!'
    cls.spots_remaining = Math.max(0, cls.spots_remaining - 1)
  } catch (e) {
    reserveError.value = true
    const data = e.response?.data
    reserveMsg.value = data?.non_field_errors?.[0] ?? data?.detail ?? 'Already reserved or an error occurred.'
  } finally {
    reserving.value = false
  }
}

async function load() {
  try {
    const endpoint = auth.isCoach ? classesApi.myClasses() : classesApi.list()
    const res = await endpoint
    allClasses.value = res.data.results ?? res.data
  } catch {}
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 16px; }
.page-header { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }

.week-nav { display: flex; align-items: center; gap: 8px; }
.week-label { font-size: 0.95rem; font-weight: 600; color: #374151; min-width: 220px; text-align: center; }
.nav-btn {
  padding: 7px 14px; background: white; border: 1px solid #e2e8f0;
  border-radius: 8px; cursor: pointer; font-size: 0.875rem; font-weight: 500;
  color: #374151; transition: all .15s;
}
.nav-btn:hover { background: #f8fafc; border-color: #cbd5e1; }
.today-btn { background: #3b82f6; color: white; border-color: #3b82f6; }
.today-btn:hover { background: #2563eb; }

.legend { display: flex; flex-wrap: wrap; gap: 12px; }
.legend-item { display: flex; align-items: center; gap: 6px; font-size: 0.8rem; color: #475569; font-weight: 500; }
.legend-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }

.calendar-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 8px;
  min-height: 500px;
}

.day-column {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 1px 3px rgba(0,0,0,0.06);
  display: flex;
  flex-direction: column;
}

.day-header {
  padding: 10px;
  background: #f8fafc;
  border-bottom: 2px solid #e2e8f0;
  text-align: center;
}
.day-header.today {
  background: #eff6ff;
  border-bottom-color: #3b82f6;
}
.day-name { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; color: #64748b; letter-spacing: 0.05em; }
.day-header.today .day-name { color: #2563eb; }
.day-date {
  font-size: 1.2rem; font-weight: 700; color: #1e293b; margin-top: 2px;
}
.day-header.today .day-date {
  background: #3b82f6; color: white;
  width: 32px; height: 32px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  margin: 4px auto 0;
}

.day-body { flex: 1; padding: 8px; display: flex; flex-direction: column; gap: 6px; }

.class-card {
  border-left: 4px solid;
  border-radius: 8px;
  padding: 8px 10px;
  cursor: pointer;
  transition: transform .1s, box-shadow .1s;
}
.class-card:hover { transform: translateY(-1px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }

.class-time { font-size: 0.7rem; font-weight: 600; color: #64748b; }
.class-title { font-size: 0.8rem; font-weight: 700; color: #1e293b; margin: 2px 0; line-height: 1.2; }
.class-meta { display: flex; align-items: center; gap: 4px; font-size: 0.7rem; color: #64748b; }
.cat-dot { width: 6px; height: 6px; border-radius: 50%; flex-shrink: 0; }
.class-spots { font-size: 0.68rem; font-weight: 600; color: #16a34a; margin-top: 2px; }
.class-spots.full { color: #dc2626; }
.class-coach { font-size: 0.68rem; color: #475569; margin-top: 2px; }

.empty-day { font-size: 0.75rem; color: #cbd5e1; text-align: center; padding: 20px 4px; }

.modal-overlay {
  position: fixed; inset: 0; background: rgba(0,0,0,0.45);
  display: flex; align-items: center; justify-content: center; z-index: 200;
}
.modal { background: white; border-radius: 16px; width: 400px; max-width: 95vw; overflow: hidden; box-shadow: 0 20px 60px rgba(0,0,0,0.2); }
.modal-top { padding: 20px 20px 16px; display: flex; justify-content: space-between; align-items: flex-start; }
.modal-cat { font-size: 0.8rem; font-weight: 700; color: white; text-transform: uppercase; letter-spacing: 0.05em; background: rgba(255,255,255,0.25); padding: 3px 10px; border-radius: 20px; }
.close-btn { background: rgba(255,255,255,0.25); border: none; color: white; width: 28px; height: 28px; border-radius: 50%; cursor: pointer; font-size: 1rem; display: flex; align-items: center; justify-content: center; }
.close-btn:hover { background: rgba(255,255,255,0.4); }
.modal-body { padding: 20px; }
.modal-body h3 { font-size: 1.2rem; font-weight: 700; margin-bottom: 6px; }
.modal-desc { font-size: 0.875rem; color: #64748b; margin-bottom: 14px; line-height: 1.5; }
.modal-info { display: flex; flex-direction: column; gap: 8px; margin-bottom: 18px; }
.info-row { display: flex; justify-content: space-between; font-size: 0.875rem; padding: 6px 0; border-bottom: 1px solid #f1f5f9; }
.info-row span { color: #64748b; }
.info-row strong { color: #1e293b; }
.info-row strong.red { color: #dc2626; }
.reserve-btn {
  width: 100%; padding: 12px; background: #3b82f6; color: white;
  border: none; border-radius: 10px; cursor: pointer; font-size: 0.95rem;
  font-weight: 600; transition: background .15s;
}
.reserve-btn:hover:not(:disabled) { background: #2563eb; }
.reserve-btn:disabled { opacity: 0.6; cursor: not-allowed; }
.reserve-msg { margin-top: 10px; font-size: 0.85rem; color: #16a34a; text-align: center; font-weight: 500; }
.reserve-msg.error { color: #dc2626; }

@media (max-width: 900px) {
  .calendar-grid { grid-template-columns: repeat(3, 1fr); }
}
@media (max-width: 600px) {
  .calendar-grid { grid-template-columns: 1fr 1fr; }
  .week-label { min-width: 140px; font-size: 0.8rem; }
}
</style>
