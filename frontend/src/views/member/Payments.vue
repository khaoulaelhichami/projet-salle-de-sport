<template>
  <div class="page">
    <h2 class="page-title">Payment History</h2>
    <div class="card">
      <div class="table-wrap">
        <table>
          <thead>
            <tr><th>Date</th><th>Amount</th><th>Method</th><th>Status</th><th>Notes</th></tr>
          </thead>
          <tbody>
            <tr v-for="p in payments" :key="p.id">
              <td>{{ p.payment_date }}</td>
              <td><strong class="amount">${{ p.amount }}</strong></td>
              <td>{{ p.payment_method_display }}</td>
              <td><span class="badge" :class="p.status">{{ p.status_display }}</span></td>
              <td>{{ p.notes || '—' }}</td>
            </tr>
            <tr v-if="payments.length === 0"><td colspan="5" class="empty">No payment records yet.</td></tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { paymentsApi } from '@/services/api'

const payments = ref([])

onMounted(async () => {
  try {
    const { data } = await paymentsApi.list()
    payments.value = data.results || data
  } catch {}
})
</script>

<style scoped>
.page { display: flex; flex-direction: column; gap: 20px; }
.page-title { font-size: 1.5rem; font-weight: 700; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.table-wrap { overflow-x: auto; }
table { width: 100%; border-collapse: collapse; }
th { text-align: left; padding: 10px 12px; font-size: 0.75rem; font-weight: 600; text-transform: uppercase; color: #64748b; border-bottom: 2px solid #f1f5f9; }
td { padding: 12px; font-size: 0.875rem; border-bottom: 1px solid #f8fafc; }
.amount { color: #15803d; font-size: 1rem; }
.badge { padding: 3px 10px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; text-transform: capitalize; }
.paid { background: #dcfce7; color: #15803d; } .pending { background: #fef3c7; color: #92400e; } .failed { background: #fee2e2; color: #991b1b; }
.empty { text-align: center; color: #94a3b8; padding: 40px; }
</style>
