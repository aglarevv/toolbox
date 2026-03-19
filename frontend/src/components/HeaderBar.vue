<template>
  <header class="header-bar">
    <div class="header-left">
      <el-button @click="emit('back')" type="text" icon="ArrowLeft" class="back-btn">
      </el-button>
      <div class="header-title">
        <span class="header-icon">{{ icon }}</span>
        <h1 class="header-name">{{ title }}</h1>
      </div>
    </div>
    <div class="header-right">
      <slot name="actions" />
    </div>
  </header>
</template>

<script setup lang="ts">
defineProps({
  icon: String,
  title: String
});

const emit = defineEmits(["back"]);
</script>

<style scoped>
.header-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  background: var(--header-bg);
  border-bottom: 1px solid var(--border);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
}

.header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.back-btn {
  width: 36px;
  height: 36px;
  padding: 0;
  border-radius: 8px;
  transition: all 0.2s ease;
}

.back-btn:hover {
  background: var(--hover-bg);
}

.header-title {
  display: flex;
  align-items: center;
  gap: 8px;
}

.header-icon {
  font-size: 24px;
}

.header-name {
  margin: 0;
  font-size: 18px;
  font-weight: 600;
  color: var(--text-h);
}

.header-right {
  display: flex;
  align-items: center;
  gap: 12px;
}
</style>
