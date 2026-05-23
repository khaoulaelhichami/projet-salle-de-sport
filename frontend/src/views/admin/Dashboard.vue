<template>
  <div class="dashboard">
    <div class="stats-grid">
      <div class="stat-card blue">
        <div class="stat-icon">👥</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.total_members }}</div>
          <div class="stat-label">Total Members</div>
        </div>
      </div>
      <div class="stat-card green">
        <div class="stat-icon">✅</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.active_memberships }}</div>
          <div class="stat-label">Active Memberships</div>
        </div>
      </div>
      <div class="stat-card purple">
        <div class="stat-icon">🏋️</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.total_coaches }}</div>
          <div class="stat-label">Coaches</div>
        </div>
      </div>
      <div class="stat-card orange">
        <div class="stat-icon">📅</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.total_classes }}</div>
          <div class="stat-label">Total Classes</div>
        </div>
      </div>
      <div class="stat-card teal">
        <div class="stat-icon">💰</div>
        <div class="stat-body">
          <div class="stat-value">${{ stats.monthly_revenue?.toFixed(0) }}</div>
          <div class="stat-label">Monthly Revenue</div>
        </div>
      </div>
      <div class="stat-card red">
        <div class="stat-icon">⚠️</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.expiring_soon }}</div>
          <div class="stat-label">Expiring Soon</div>
        </div>
      </div>
      <div class="stat-card indigo">
        <div class="stat-icon">📊</div>
        <div class="stat-body">
          <div class="stat-value">${{ stats.annual_revenue?.toFixed(0) }}</div>
          <div class="stat-label">Annual Revenue</div>
        </div>
      </div>
      <div class="stat-card yellow">
        <div class="stat-icon">🔧</div>
        <div class="stat-body">
          <div class="stat-value">{{ stats.equipment_needing_maintenance }}</div>
          <div class="stat-label">Needs Maintenance</div>
        </div>
      </div>
    </div>

    <div class="dashboard-grid">
      <div class="card chart-card">
        <div class="card-header">
          <h3>Monthly Revenue</h3>
        </div>
        <div class="chart-wrap">
          <div class="bar-chart">
            <div
              v-for="d in stats.monthly_chart_data"
              :key="d.month"
              class="bar-item"
            >
              <div class="bar-label">${{ (d.revenue/1000).toFixed(1) }}k</div>
              <div
                class="bar"
                :style="{ height: maxRevenue > 0 ? (d.revenue / maxRevenue * 180) + 'px' : '4px' }"
              ></div>
              <div class="bar-month">{{ months[d.month - 1] }}</div>
            </div>
          </div>
        </div>
      </div>

      <div class="card today-card">
        <div class="card-header"><h3>Today's Overview</h3></div>
        <div class="today-items">
          <div class="today-item">
            <div class="today-icon blue-bg">📅</div>
            <div><div class="today-val">{{ stats.today_classes }}</div><div class="today-lbl">Classes Today</div></div>
          </div>
          <div class="today-item">
            <div class="today-icon green-bg">🏃</div>
            <div><div class="today-val">{{ stats.today_attendance }}</div><div class="today-lbl">Check-ins</div></div>
          </div>
          <div class="today-item">
            <div class="today-icon purple-bg">🔔</div>
            <div><div class="today-val">{{ stats.unread_notifications }}</div><div class="today-lbl">Unread Alerts</div></div>
          </div>
          <div class="today-item">
            <div class="today-icon orange-bg">🔧</div>
            <div><div class="today-val">{{ stats.equipment_count }}</div><div class="today-lbl">Equipment Items</div></div>
          </div>
        </div>
      </div>
    </div>

    <div class="quick-actions card">
      <div class="card-header"><h3>Quick Actions</h3></div>
      <div class="actions-row">
        <RouterLink to="/admin/members" class="action-btn blue-btn">+ Add Member</RouterLink>
        <RouterLink to="/admin/classes" class="action-btn purple-btn">+ New Class</RouterLink>
        <RouterLink to="/admin/memberships" class="action-btn green-btn">+ New Membership</RouterLink>
        <RouterLink to="/admin/payments" class="action-btn orange-btn">+ Record Payment</RouterLink>
        <RouterLink to="/admin/equipments" class="action-btn teal-btn">+ Add Equipment</RouterLink>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { dashboardApi } from '@/services/api'

const stats = ref({
  total_members: 0, active_members: 0, total_coaches: 0,
  total_classes: 0, today_classes: 0, today_attendance: 0,
  active_memberships: 0, expiring_soon: 0,
  monthly_revenue: 0, annual_revenue: 0,
  equipment_count: 0, equipment_needing_maintenance: 0,
  unread_notifications: 0, monthly_chart_data: [],
})
const months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
const maxRevenue = computed(() => Math.max(...(stats.value.monthly_chart_data?.map(d => d.revenue) || [1])))

onMounted(async () => {
  try {
    const { data } = await dashboardApi.stats()
    stats.value = data
  } catch (e) { console.error(e) }
})
</script>

<style scoped>
.dashboard { display: flex; flex-direction: column; gap: 24px; }
.stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.stat-card {
  background: white; border-radius: 12px; padding: 20px;
  display: flex; align-items: center; gap: 16px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.06); border-left: 4px solid;
  transition: transform .15s;
}
.stat-card:hover { transform: translateY(-2px); box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
.blue { border-color: #3b82f6; }
.green { border-color: #22c55e; }
.purple { border-color: #a855f7; }
.orange { border-color: #f97316; }
.teal { border-color: #14b8a6; }
.red { border-color: #ef4444; }
.indigo { border-color: #6366f1; }
.yellow { border-color: #eab308; }
.stat-icon { font-size: 1.8rem; }
.stat-value { font-size: 1.75rem; font-weight: 700; color: #0f172a; }
.stat-label { font-size: 0.8rem; color: #64748b; margin-top: 2px; }
.dashboard-grid { display: grid; grid-template-columns: 2fr 1fr; gap: 20px; }
.card { background: white; border-radius: 12px; padding: 20px; box-shadow: 0 1px 3px rgba(0,0,0,0.06); }
.card-header { margin-bottom: 20px; }
.card-header h3 { font-size: 1rem; font-weight: 600; color: #1e293b; }
.chart-wrap { overflow-x: auto; }
.bar-chart { display: flex; align-items: flex-end; gap: 8px; height: 220px; padding-bottom: 30px; min-width: 500px; }
.bar-item { display: flex; flex-direction: column; align-items: center; flex: 1; }
.bar-label { font-size: 0.65rem; color: #64748b; margin-bottom: 4px; }
.bar { background: linear-gradient(to top, #3b82f6, #93c5fd); border-radius: 4px 4px 0 0; width: 100%; min-height: 4px; transition: height .5s ease; }
.bar-month { font-size: 0.7rem; color: #94a3b8; margin-top: 6px; }
.today-items { display: flex; flex-direction: column; gap: 16px; }
.today-item { display: flex; align-items: center; gap: 14px; padding: 12px; background: #f8fafc; border-radius: 10px; }
.today-icon { width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem; }
.blue-bg { background: #dbeafe; }
.green-bg { background: #dcfce7; }
.purple-bg { background: #f3e8ff; }
.orange-bg { background: #ffedd5; }
.today-val { font-size: 1.3rem; font-weight: 700; color: #1e293b; }
.today-lbl { font-size: 0.75rem; color: #64748b; }
.quick-actions { }
.actions-row { display: flex; gap: 12px; flex-wrap: wrap; }
.action-btn { padding: 10px 20px; border-radius: 8px; text-decoration: none; font-size: 0.875rem; font-weight: 600; transition: all .15s; }
.blue-btn { background: #dbeafe; color: #1e40af; } .blue-btn:hover { background: #bfdbfe; }
.purple-btn { background: #f3e8ff; color: #6b21a8; } .purple-btn:hover { background: #e9d5ff; }
.green-btn { background: #dcfce7; color: #14532d; } .green-btn:hover { background: #bbf7d0; }
.orange-btn { background: #ffedd5; color: #9a3412; } .orange-btn:hover { background: #fed7aa; }
.teal-btn { background: #ccfbf1; color: #134e4a; } .teal-btn:hover { background: #99f6e4; }
@media (max-width: 1200px) { .stats-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 768px) { .stats-grid { grid-template-columns: 1fr 1fr; } .dashboard-grid { grid-template-columns: 1fr; } }
</style>
