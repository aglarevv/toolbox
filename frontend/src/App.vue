<!-- App.vue -->
<script setup lang="ts">
import { ref, onMounted } from "vue";
import { getTools } from "./api";
import ToolLayout from "./components/ToolLayout.vue";

const tools = ref({});
const currentTool = ref(""); // 默认空字符串，显示欢迎屏幕

onMounted(async () => {
  tools.value = await getTools();
});
</script>

<template>
  <ToolLayout :tools="tools" v-model="currentTool" />
</template>