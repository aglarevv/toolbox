<template>
  <div class="welcome-container">
    <div class="welcome-header">
      <h1 class="welcome-title">欢迎使用工具箱</h1>
      <p class="welcome-subtitle">选择一个工具开始</p>
    </div>

    <div class="tools-list">
      <ToolCard
        v-for="(item, index) in toolList"
        :key="item[0]"
        :tool-key="item[0]"
        :icon="getToolIcon(item[0])"
        :title="item[1]"
        :description="getToolDescription(item[0])"
        @select="emit('select', $event)"
        :style="{ animation: `fadeInUp 0.5s ease-out ${0.2 + index * 0.1}s both` }"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue";
import ToolCard from "./ToolCard.vue";

const props = defineProps(["tools"]);
const emit = defineEmits(["select"]);

const toolList = computed(() => Object.entries(props.tools));

const getToolIcon = (toolKey: string) => {
  const icons = {
    excel_to_sqlite: "📊"
  };
  return icons[toolKey] || "🔧";
};

const getToolDescription = (toolKey: string) => {
  const descriptions = {
    excel_to_sqlite: "将Excel文件转换为SQLite数据库"
  };
  return descriptions[toolKey] || "功能描述";
};
</script>

<style scoped>
.welcome-container {
  flex: 1;
  padding: 40px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
}

.welcome-header {
  margin-bottom: 40px;
}

.welcome-title {
  margin: 0;
  font-size: 32px;
  font-weight: 700;
  color: var(--text-h);
  line-height: 1.2;
}

.welcome-subtitle {
  margin: 8px 0 0;
  font-size: 16px;
  color: var(--text);
}

.tools-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-width: 600px;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
