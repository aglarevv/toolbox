# backend/tools/registry.py

from .excel_to_sqlite import excel_to_sqlite

TOOLS = {
    "excel_to_sqlite": {
        "name": "Excel转SQLite",
        "handler": excel_to_sqlite,
        "params": ["excel_path", "db_path"]
    }
}

def run_tool(name, params):
    if name not in TOOLS:
        return {"success": False, "msg": f"工具不存在: {name}"}
    
    try:
        return TOOLS[name]["handler"](**params)
    except Exception as e:
        return {"success": False, "msg": str(e)}

def list_tools():
    return {k: v["name"] for k, v in TOOLS.items()}