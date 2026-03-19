# excel_to_sqlite.py

import pandas as pd
import sqlite3
import os

def excel_to_sqlite(excel_file_path, sqlite_db_path, if_exists="replace"):
    logs = []

    if not os.path.exists(excel_file_path):
        return {"success": False, "msg": f"Excel不存在: {excel_file_path}"}

    try:
        excel_data = pd.read_excel(excel_file_path, sheet_name=None, engine="openpyxl")
    except Exception as e:
        return {"success": False, "msg": f"读取Excel失败: {e}"}

    try:
        conn = sqlite3.connect(sqlite_db_path)
    except Exception as e:
        return {"success": False, "msg": f"SQLite连接失败: {e}"}

    success_sheets = []
    failed_sheets = []

    for sheet_name, df in excel_data.items():
        df = df.dropna(how="all").reset_index(drop=True)
        table_name = sheet_name.replace(" ", "_")

        try:
            df.to_sql(
                name=table_name,
                con=conn,
                if_exists=if_exists,
                index=False,
                chunksize=1000
            )
            success_sheets.append(sheet_name)
            logs.append(f"✅ {sheet_name} 成功")
        except Exception as e:
            failed_sheets.append(sheet_name)
            logs.append(f"❌ {sheet_name} 失败: {e}")

    conn.close()

    return {
        "success": len(failed_sheets) == 0,
        "logs": logs,
        "success_count": len(success_sheets),
        "fail_count": len(failed_sheets)
    }