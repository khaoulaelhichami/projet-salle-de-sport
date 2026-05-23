<template>
  <div class="page">
    <div class="page-header">
      <h2>Available Classes</h2>
    </div>

    <div class="tabs">
      <button :class="{ active: tab === 'browse' }" @click="tab = 'browse'">Browse Classes</button>
      <button :class="{ active: tab === 'my' }" @click="tab = 'my'">My Reservations ({{ myReservations.length }})</button>
    </div>

    <div v-if="tab === 'browse'">
      <div class="filter-bar">
        <select v-model="catFilter" class="filter-select">
          <option value="">All Categories</option>
          <option value="fitness">Fitness</option>
          <option value="musculation">Musculation</option>
          <option value="yoga">Yoga</option>
          <option value="cardio">Cardio</option>
          <option value="crossfit">CrossFit</option>
          <option value="zumba">Zumba</option>
        </select>
      </div>
      <div class="classes-grid">
        <div v-for="cls in filteredClasses" :key="cls.id" class="class-card">
          <div class="class-card-header" :class="cls.category">
            <div class="class-cat">{{ cls.category_display }}</div>
            <div class="class-spots-badge" :class="{ full: cls.spots_remaining === 0 }">
              {{ cls.spots_remaining === 0 ? 'Full' : cls.spots_remaining + ' spots' }}
            </div>
          </div>
          <div class="class-card-body">
            <h3>{{ cls.title }}</h3>
            <p class="class-desc">{{ cls.description || 'Join us for this great class!' }}</p>
            <div class="class-details">
              <div class="detail"><span>📅</span> {{ cls.date }}</div>
              <div class="detail"><span>⏰</span> {{ cls.start_time }} - {{ cls.end_time }}</div>
              <div class="detail"><span>👤</span> {{ cls.coach_detail?.first_name }} {{ cls.coach_detail?.last_name }}</div>
              <div class="detail"><span>👥</span> {{ cls.reservation_count }}/{{ cls.capacity }}</div>
            </div>
          </div>
          <div class="class-card-footer">
            <button
              v-if="!isReserved(cls.id)"
              @click="reserve(cls)"
              class="reserve-btn"
              :disabled="cls.spots_remaining === 0 || reserving === cls.id"
            >
              {{ reserving === cls.id ? 'Booking...' : 'Reserve Spot' }}
            </button>
            <button v-else @click="cancelReservation(cls.id)" class="cancel-btn">Cancel Reservation</button>
          </div>
        </div>
        <div v-if="filteredClasses.length === 0" class="empty-card">No classes available.</div>
      </div>
    </div>

    <div v-if="tab === 'my'" class="card">
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Class</th><th>Date</th><th>Time</th><th>Status</th><th>Actions</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in myReservations" :key="r.id">
              <td><strong>{{ r.class_detail?.title }}</strong></td>
              <td>{{ r.class_detail?.date }}</td>
              <td>{{ r.class_detail?.start_time }} - {{ r.class_detail?.end_time }}</td>
              <td><span class="res-badge" :class="r.status">{{ r.status_display }}</span></td>
              <td>
                <button v-if="r.status === 'confirmed'" @click="cancelRes(r.id)" class="small-cancel">Cancel</button>
              </td>
            </tr>
            <tr v-if="myReservations.length === 0"><td colspan="5" class="empty">No reservations yet.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { classesApi } from '@/services/api'

const classes = ref([])
const myReservations = ref([])
const catFilter = ref('')
const tab = ref('browse')
const reserving = ref(null)

const filteredClasses = computed(() => {
  const today = new Date().toISOString().split('T')[0]
  return classes.value.filter(c =>
    c.date >= today && (!catFilter.value || c.category === catFilter.value)
  )
})

function isReserved(classId) {
  return myReservations.value.some(r => r.gym_class === classId && r.status === 'confirmed')
}

function getReservationId(classId) {
  return myReservations.value.find(r => r.gym_class === classId)?.id
}

async function reserve(cls) {
  if (cls.spots_remaining === 0) return
  reserving.value = cls.id
  try {
    await classesApi.reserve({ gym_class: cls.id })
    await load()
  } catch (e) {
    alert(e.response?.data?.detail || 'Could not reserve.')
  } finally { reserving.value = null }
}

async function cancelReservation(classId) {
  const id = getReservationId(classId)
  if (!id || !confirm('Cancel reservation?')) return
  try { await classesApi.cancelReservation(id); await load() } catch {}
}

async function cancelRes(id) {
  if (!confirm('Cancel reservation?')) return
  try { await classesApi.cancelReservation(id); await load() } catch {}
}

async function load() {
  const [cls, res] = await Promise.all([classesApi.list(), classesApi.reservations()])
  classes.value = cls.data.results || cls.data
  myReservations.value = res.data.results || res.data
}

onMounted(load)
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.tabs { display: flex; gap: 4px; background: #f1f5f9; padding: 4px; border-radius: 10px; width: fit-content; }
.tabs button { padding: 8px 18px; border: none; background: none; border-radius: 8px; cursor: pointer; font-size: 0.875rem; font-weight: 500; color: #64748b; transition: all .15s; }
.tabs button.active { background: white; color: #1e293b; font-weight: 600; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
.filter-bar { display: flex; gap: 12px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
.classes-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 16px; }
.class-card { background: white; border-radius: 14px; overflow: hidden; box-shadow: 0 1px 3px rgba(0,0,0,0.06); transition: transform .15s; }
.class-card:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.class-card-header { padding: 16px; display: flex; justify-content: space-between; align-items: center; }
.yoga { background: linear-gradient(135deg, #f3e8ff, #e9d5ff); } .cardio { background: linear-gradient(135deg, #fee2e2, #fecaca); } .crossfit { background: linear-gradient(135deg, #ffedd5, #fed7aa); } .zumba { background: linear-gradient(135deg, #fce7f3, #fbcfe8); } .fitness { background: linear-gradient(135deg, #dbeafe, #bfdbfe); } .musculation { background: linear-gradient(135deg, #dcfce7, #bbf7d0); }
.class-cat { font-weight: 700; font-size: 0.85rem; color: #374151; }
.class-spots-badge { font-size: 0.75rem; font-weight: 600; background: white; padding: 3px 8px; border-radius: 20px; color: #22c55e; }
.class-spots-badge.full { color: #ef4444; }
.class-card-body { padding: 16px; }
.class-card-body h3 { font-size: 1rem; font-weight: 700; color: #1e293b; margin-bottom: 6px; }
.class-desc { font-size: 0.8rem; color: #64748b; margin-bottom: 12px; }
.class-details { display: flex; flex-direction: column; gap: 4px; }
.detail { font-size: 0.8rem; color: #475569; display: flex; gap: 6px; }
.class-card-footer { padding: 12px 16px; border-top: 1px solid #f1f5f9; }
.reserve-btn { width: 100%; padding: 9px; background: #3b82f6; color: white; border: none; border-radius: 8px; font-weight: 600; cursor: pointer; font-size: 0.875rem; }
.reserve-btn:hover { background: #2563eb; }
.reserve-btn:disabled { opacity: 0.5; cursor: not-allowed; }
.cancel-btn { width: 100%; padding: 9px; background: #fee2e2; color: #991b1b; border: none; border-radius: 8px; font-weight: 600; cursor: pointer; font-size: 0.875rem; }
.empty-card { background: white; border-radius: 14px; padding: 60px; text-align: center; color: #94a3b8; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.res-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; background: #dcfce7; color: #15803d; }
.res-badge.cancelled { background: #fee2e2; color: #991b1b; }
.small-cancel { padding: 5px 12px; background: #fee2e2; color: #991b1b; border: none; border-radius: 6px; cursor: pointer; font-size: 0.8rem; font-weight: 500; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
@media (max-width: 768px) { .classes-grid { grid-template-columns: 1fr; } }
</style>
