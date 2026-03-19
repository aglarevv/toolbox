# backend/main.py

import webview
from tools.registry import run_tool, list_tools

class Api:

    def run_tool(self, name, params):
        return run_tool(name, params)

    def list_tools(self):
        return list_tools()

    def select_file(self):
        return webview.windows[0].create_file_dialog(webview.OPEN_DIALOG)

    def save_file(self):
        return webview.windows[0].create_file_dialog(webview.SAVE_DIALOG)

api = Api()


if __name__ == "__main__":
    webview.create_window(
        "工具箱",
        "../frontend/dist/index.html",
        js_api=api,
        width=800,
        height=600,
        resizable=True,

        min_size=(800, 600)
    )
    webview.start(debug=False)