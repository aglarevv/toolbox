<template>
  <aside class="sidebar">
    <div class="sidebar-header">
      <h2>工具箱</h2>
    </div>
    <nav class="sidebar-nav">
      <button
        v-for="(item, index) in toolList"
        :key="item[0]"
        class="nav-item"
        :class="{ active: modelValue === item[0] }"
        @click="emit('update:modelValue', item[0])"
      >
        <span class="nav-icon">{{ getToolIcon(item[0]) }}</span>
        <span class="nav-label">{{ item[1] }}</span>
      </button>
    </nav>
  </aside>
</template>

<script setup lang="ts">
import { computed } from "vue";

const props = defineProps(["tools", "modelValue"]);
const emit = defineEmits(["update:modelValue"]);

const toolList = computed(() => Object.entries(props.tools));

const getToolIcon = (toolKey: string) => {
  const icons = {
    excel_to_sqlite: "📊"
  };
  return icons[toolKey] || "🔧";
};
</script>

<style scoped>
.sidebar {
  width: 200px;
  background: var(--sidebar-bg);
  border-right: 1px solid var(--border);
  display: flex;
  flex-direction: column;
  padding: 20px 0;
  overflow-y: auto;
}

.sidebar-header {
  padding: 0 20px 20px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 20px;
}

.sidebar-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 600;
  color: var(--text-h);
}

.sidebar-nav {
  padding: 0 12px;
  flex: 1;
}

.nav-item {
  width: 100%;
  padding: 12px 16px;
  margin-bottom: 8px;
  background: transparent;
  border: none;
  border-radius: 10px;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 12px;
  transition: all 0.2s ease;
  color: var(--text);
  font-size: 14px;
  font-weight: 500;
}

.nav-item:hover {
  background: var(--hover-bg);
}

.nav-item.active {
  background: var(--accent-light);
  color: var(--accent);
}

.nav-icon {
  font-size: 20px;
  min-width: 20px;
}

.nav-label {
  flex: 1;
  text-align: left;
}
</style>
