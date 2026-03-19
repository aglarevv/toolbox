// src/api.ts

declare global {
  interface Window {
    pywebview?: {
      api: {
        run_tool: (name: string, params: any) => Promise<any>;
        list_tools: () => Promise<any>;
        select_file: () => Promise<any>;
        save_file: () => Promise<any>;
      };
    };
  }
}

const isDev = import.meta.env.DEV;
const hasPywebview = typeof window !== 'undefined' && window.pywebview?.api;

export async function runTool(name: string, params: any) {
  if (isDev || !hasPywebview) {
    // 开发模式或没有pywebview时模拟
    console.log(`模拟运行工具: ${name}`, params);
    return {
      success: true,
      msg: "模拟成功",
      logs: ["模拟日志1", "模拟日志2"]
    };
  }
  return await window.pywebview.api.run_tool(name, params);
}

export async function getTools() {
  if (isDev || !hasPywebview) {
    // 开发模式或没有pywebview时模拟
    return {
      excel_to_sqlite: "Excel → SQLite"
    };
  }
  return await window.pywebview.api.list_tools();
}

export async function selectFile() {
  if (isDev || !hasPywebview) {
    // 开发模式或没有pywebview时模拟
    console.log("模拟文件选择");
    return ["/path/to/mock/file.xlsx"];
  }
  try {
    const result = await window.pywebview.api.select_file();
    console.log("文件选择结果:", result);
    return result;
  } catch (error) {
    console.error("文件选择失败:", error);
    throw error;
  }
}

export async function saveFile() {
  if (isDev || !hasPywebview) {
    // 开发模式或没有pywebview时模拟
    console.log("模拟保存文件选择");
    return ["/path/to/mock/output.db"];
  }
  try {
    const result = await window.pywebview.api.save_file();
    console.log("保存文件选择结果:", result);
    return result;
  } catch (error) {
    console.error("保存文件选择失败:", error);
    throw error;
  }
}