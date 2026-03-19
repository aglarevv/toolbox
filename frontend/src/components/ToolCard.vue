<template>
  <div class="tool-card" @click="emit('select', toolKey)">
    <div class="card-icon">{{ icon }}</div>
    <div class="card-content">
      <h3 class="card-title">{{ title }}</h3>
      <p class="card-description">{{ description }}</p>
    </div>
    <div class="card-arrow">
      <span class="arrow-icon">→</span>
    </div>
  </div>
</template>

<script setup lang="ts">
defineProps({
  toolKey: String,
  icon: String,
  title: String,
  description: String
});

const emit = defineEmits(["select"]);
</script>

<style scoped>
.tool-card {
  display: flex;
  align-items: center;
  padding: 16px;
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
  gap: 12px;
}

.tool-card:hover {
  background: var(--card-hover-bg);
  border-color: var(--accent);
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
}

.card-icon {
  font-size: 36px;
  min-width: 50px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.card-content {
  flex: 1;
  min-width: 0;
}

.card-title {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: var(--text-h);
}

.card-description {
  margin: 4px 0 0;
  font-size: 13px;
  color: var(--text);
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.card-arrow {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 24px;
  height: 24px;
  color: var(--text-light);
  font-size: 18px;
}

.tool-card:hover .card-arrow {
  color: var(--accent);
}
</style>
