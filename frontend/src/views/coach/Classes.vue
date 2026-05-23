<template>
  <div class="page">
    <div class="page-header">
      <h2>My Classes</h2>
    </div>
    <div class="card">
      <div class="table-toolbar">
        <input v-model="search" placeholder="Search..." class="search-input" />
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
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Class</th><th>Category</th><th>Date</th><th>Time</th><th>Enrolled</th><th>Spots Left</th></tr>
          </thead>
          <tbody>
            <tr v-for="cls in filtered" :key="cls.id">
              <td><strong>{{ cls.title }}</strong><br><small>{{ cls.description }}</small></td>
              <td><span class="cat-badge" :class="cls.category">{{ cls.category_display }}</span></td>
              <td>{{ cls.date }}</td>
              <td>{{ cls.start_time }} - {{ cls.end_time }}</td>
              <td>{{ cls.reservation_count }}</td>
              <td>
                <span class="spots" :class="{ full: cls.spots_remaining === 0 }">{{ cls.spots_remaining }}</span>
              </td>
            </tr>
            <tr v-if="filtered.length === 0"><td colspan="6" class="empty">No classes found.</td></tr>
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
const search = ref('')
const catFilter = ref('')

const filtered = computed(() => {
  const s = search.value.toLowerCase()
  return classes.value.filter(c =>
    c.title.toLowerCase().includes(s) && (!catFilter.value || c.category === catFilter.value)
  )
})

onMounted(async () => {
  try {
    const { data } = await classesApi.myClasses()
    classes.value = data.results || data
  } catch {}
})
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-header h2 { font-size: 1.5rem; font-weight: 700; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-toolbar { display: flex; gap: 12px; margin-bottom: 16px; }
.search-input { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; max-width: 260px; }
.filter-select { padding: 9px 14px; border: 1px solid #e2e8f0; border-radius: 8px; font-size: 0.9rem; outline: none; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; } td small { color: #94a3b8; }
.cat-badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; }
.yoga { background: #f3e8ff; color: #6b21a8; } .cardio { background: #fee2e2; color: #991b1b; } .crossfit { background: #ffedd5; color: #9a3412; } .zumba { background: #fce7f3; color: #831843; } .fitness { background: #dbeafe; color: #1e40af; } .musculation { background: #dcfce7; color: #14532d; }
.spots { font-weight: 700; color: #22c55e; }
.spots.full { color: #ef4444; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
