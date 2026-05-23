<template>
  <div class="app-shell">
    <Sidebar :collapsed="sidebarCollapsed" @toggle="sidebarCollapsed = !sidebarCollapsed" />
    <div class="main-area" :class="{ expanded: sidebarCollapsed }">
      <TopBar @toggle-sidebar="sidebarCollapsed = !sidebarCollapsed" />
      <main class="page-content">
        <RouterView v-slot="{ Component }">
          <Transition name="fade" mode="out-in">
            <component :is="Component" />
          </Transition>
        </RouterView>
      </main>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Sidebar from '@/components/Sidebar.vue'
import TopBar from '@/components/TopBar.vue'

const sidebarCollapsed = ref(false)
</script>

<style scoped>
.app-shell { display: flex; min-height: 100vh; }
.main-area { flex: 1; margin-left: 260px; transition: margin-left .3s ease; display: flex; flex-direction: column; min-height: 100vh; }
.main-area.expanded { margin-left: 72px; }
.page-content { flex: 1; padding: 24px; overflow-x: hidden; }
@media (max-width: 768px) {
  .main-area { margin-left: 0; }
}
</style>
