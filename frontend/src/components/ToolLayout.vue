<!-- components/ToolLayout.vue -->
<script setup lang="ts">
import { computed } from "vue";
import ExcelToSqlite from "./ExcelToSqlite.vue";
import Sidebar from "./Sidebar.vue";
import WelcomeScreen from "./WelcomeScreen.vue";

const props = defineProps(["tools", "modelValue"]);
const emit = defineEmits(["update:modelValue"]);

const componentMap = {
  excel_to_sqlite: ExcelToSqlite,
};

const currentComponent = computed(() => componentMap[props.modelValue]);

const handleBack = () => {
  emit('update:modelValue', '');
};
</script>

<template>
  <div class="layout">
    <div class="content-wrapper">
      <Sidebar :tools="props.tools" :model-value="props.modelValue" @select="emit('update:modelValue', $event)" />

      <main class="tool-main">
        <WelcomeScreen v-if="!props.modelValue" :tools="props.tools" @select="emit('update:modelValue', $event)" />
        <component v-else :is="currentComponent" @back="handleBack" />
      </main>
    </div>
  </div>
</template>

<style scoped>
.layout {
  display: flex;
  flex-direction: column;
  height: 100vh;
  background: var(--bg);
  overflow: hidden;
}

.content-wrapper {
  display: flex;
  flex: 1;
  overflow: hidden;
}

.tool-main {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}
</style>