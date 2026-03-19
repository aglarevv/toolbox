<!-- components/ExcelToSqlite.vue -->
<script setup lang="ts">
import { ref } from "vue";
import { runTool, selectFile, saveFile } from "../api";
import { ElMessage } from "element-plus";
import HeaderBar from "./HeaderBar.vue";

const emit = defineEmits(['back']);

const excel = ref("");
const db = ref("");
const logs = ref<string[]>([]);
const loading = ref(false);
const selectingExcel = ref(false);
const selectingDb = ref(false);
const success = ref(false);

const chooseExcel = async () => {
  selectingExcel.value = true;
  try {
    const res = await selectFile();
    if (res && res.length > 0) {
      excel.value = res[0];
      addLog(`已选择Excel文件: ${res[0]}`, 'info');
    }
  } catch (error) {
    addLog('选择Excel文件失败', 'error');
  } finally {
    selectingExcel.value = false;
  }
};

const chooseDb = async () => {
  selectingDb.value = true;
  try {
    const res = await saveFile();
    if (res && res.length > 0) {
      db.value = res[0];
      addLog(`已选择输出位置: ${res[0]}`, 'info');
    }
  } catch (error) {
    addLog('选择输出位置失败', 'error');
  } finally {
    selectingDb.value = false;
  }
};

const handleRun = async () => {
  if (!excel.value || !db.value) {
    ElMessage.error("请先选择文件和输出位置");
    return;
  }

  loading.value = true;
  success.value = false;
  addLog("开始转换Excel文件...", 'info');

  try {
    const res = await runTool("excel_to_sqlite", {
      excel_file_path: excel.value,
      sqlite_db_path: db.value
    });

    logs.value = res.logs || [];

    if (res.success) {
      success.value = true;
      addLog("转换完成！", 'success');
      ElMessage.success("转换成功！");
    } else {
      addLog("转换失败", 'error');
      ElMessage.error("转换失败！");
    }
  } catch (error) {
    addLog(`转换过程中发生错误: ${error}`, 'error');
    ElMessage.error("转换失败！");
  } finally {
    loading.value = false;
  }
};

const addLog = (message: string, type: string = 'info') => {
  logs.value.push(`[${type.toUpperCase()}] ${message}`);
};

const clearLogs = () => {
  logs.value = [];
};

const getCurrentTime = () => {
  return new Date().toLocaleTimeString();
};

const getLogClass = (log: string) => {
  if (log.includes('[SUCCESS]')) return 'log-success';
  if (log.includes('[ERROR]')) return 'log-error';
  if (log.includes('[INFO]')) return 'log-info';
  return 'log-default';
};
</script>

<template>
  <div class="tool-container">
    <HeaderBar icon="📊" title="Excel → SQLite" @back="$emit('back')" />

    <main class="tool-content">
      <div class="section">
        <label class="section-label">源文件</label>
        <div class="file-input-group">
          <el-input
            v-model="excel"
            placeholder="选择 Excel 文件"
            readonly
            class="file-input"
          >
            <template #prepend>
              <span class="file-badge">.xlsx</span>
            </template>
            <template #append>
              <el-button
                @click="chooseExcel"
                type="primary"
                :loading="selectingExcel"
                size="small"
              >
                选择
              </el-button>
            </template>
          </el-input>
          <p class="input-hint" v-if="excel">选中: {{ excel.split('/').pop() }}</p>
        </div>
      </div>

      <div class="section">
        <label class="section-label">目标位置</label>
        <div class="file-input-group">
          <el-input
            v-model="db"
            placeholder="选择保存位置"
            readonly
            class="file-input"
          >
            <template #prepend>
              <span class="file-badge">.db</span>
            </template>
            <template #append>
              <el-button
                @click="chooseDb"
                type="primary"
                :loading="selectingDb"
                size="small"
              >
                选择
              </el-button>
            </template>
          </el-input>
          <p class="input-hint" v-if="db">保存位置: {{ db.split('/').pop() }}</p>
        </div>
      </div>

      <div class="action-section">
        <el-button
          type="primary"
          size="large"
          @click="handleRun"
          :loading="loading"
          :disabled="!excel || !db"
          class="run-btn"
        >
          开始转换
        </el-button>

        <div class="action-info" v-if="!excel || !db">
          <el-alert
            title="请先选择文件"
            description="需要选择Excel文件和输出数据库位置才能开始转换"
            type="info"
            :closable="false"
            show-icon
          />
        </div>
      </div>

      <div class="log-section" v-if="logs.length > 0">
        <div class="log-header">
          <h3>转换日志</h3>
          <el-button @click="clearLogs" type="text" size="small">清空日志</el-button>
        </div>
        <div class="logs-container">
          <div
            v-for="(log, index) in logs"
            :key="index"
            class="log-item"
            :class="getLogClass(log)"
          >
            <span class="log-time">{{ getCurrentTime() }}</span>
            <span class="log-text">{{ log }}</span>
          </div>
        </div>
      </div>

      <div v-if="success" class="success-message">
        <el-alert
          title="转换成功！"
          description="Excel文件已成功转换为SQLite数据库"
          type="success"
          :closable="false"
          show-icon
        />
      </div>
    </main>
  </div>
</template>
<style scoped>
.tool-container {
  display: flex;
  flex-direction: column;
  height: 100vh;
}

.tool-content {
  flex: 1;
  padding: 24px 32px;
  overflow-y: auto;
}

.section {
  margin-bottom: 32px;
}

.section-label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  color: var(--text-light);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  margin-bottom: 8px;
}

.file-input-group {
  max-width: 500px;
}

.file-input {
  border-radius: 8px;
}

.file-badge {
  background: var(--accent-light);
  color: var(--accent);
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
}

.input-hint {
  margin: 8px 0 0;
  font-size: 12px;
  color: var(--text-light);
}

.action-section {
  margin-bottom: 32px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.run-btn {
  min-width: 160px;
  border-radius: 8px;
  align-self: flex-start;
}

.action-info {
  margin-top: 0;
}

.log-section {
  margin-top: 40px;
  border-top: 1px solid var(--border);
  padding-top: 24px;
}

.log-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.log-header h3 {
  margin: 0;
  color: var(--text-h);
  font-size: 18px;
}

.logs-container {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 8px;
  padding: 16px;
  max-height: 300px;
  overflow-y: auto;
  font-family: 'Monaco', 'Menlo', monospace;
  font-size: 12px;
}

.log-item {
  display: flex;
  align-items: flex-start;
  margin-bottom: 8px;
  padding: 8px 12px;
  border-radius: 6px;
  line-height: 1.4;
}

.log-item.log-success {
  background-color: rgba(40, 202, 66, 0.1);
  border-left: 3px solid #28ca42;
}

.log-item.log-error {
  background-color: rgba(255, 95, 87, 0.1);
  border-left: 3px solid #ff5f57;
}

.log-item.log-info {
  background-color: rgba(0, 123, 255, 0.1);
  border-left: 3px solid var(--accent);
}

.log-item.log-default {
  background-color: rgba(0, 0, 0, 0.05);
}

.log-time {
  color: var(--text);
  font-size: 11px;
  margin-right: 12px;
  min-width: 80px;
  opacity: 0.7;
  flex-shrink: 0;
}

.log-text {
  flex: 1;
  word-break: break-word;
  color: var(--text);
}

.success-message {
  margin-top: 24px;
}

@media (max-width: 768px) {
  .tool-content {
    padding: 16px 20px;
  }

  .run-btn {
    width: 100%;
    align-self: stretch;
  }
}
</style>