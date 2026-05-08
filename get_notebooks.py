import sys
from notebooklm_mcp.auth import load_cached_tokens
from notebooklm_mcp.api_client import NotebookLMClient

def get_notebooks():
    tokens = load_cached_tokens()
    if not tokens:
        print("尚未登入！請先在終端機執行：")
        print("C:\\Users\\bacon\\.local\\bin\\notebooklm-mcp-auth.exe")
        sys.exit(1)

    client = NotebookLMClient(
        cookies=tokens.cookies,
        csrf_token=tokens.csrf_token,
        session_id=tokens.session_id
    )
    
    try:
        notebooks = client.list_notebooks()
        return notebooks
    except Exception as e:
        print(f"取得筆記本失敗: {e}")
        sys.exit(1)

def export_to_markdown(notebooks, output_file="notebooks_list.md"):
    import os
    import re

    # 1. 讀取現有的筆記本 ID (如果檔案存在)
    existing_ids = set()
    if os.path.exists(output_file):
        with open(output_file, "r", encoding="utf-8") as f:
            content = f.read()
            # 尋找所有 `uuid-format` 的 ID
            existing_ids = set(re.findall(r"`([a-f0-9-]{36})`", content))

    target_titles = [
        "GT系統說明書與技術規範", "ST冷凝器與飼水系統說明書", "HRSG系統說明書",
        "興達電廠燃氣更新計畫：系統操作與安裝手冊", "AI篩選全黑啟動_格蘭氣封",
        "GT 專屬儀控系統說明書與技術規範", "ST汽輪機本體與蒸汽旁通說明", "GT概念學習資料",
        "GE燃氣發電系統自動程序控制說明文件", "Block1系統說明書", "機組控制系統DCS試運轉手冊",
        "FWP中高壓飼水泵", "CEP冷凝水泵"
    ]
    
    # 2. 分群邏輯
    # 群組 1: 固定指定的系統說明書群組
    group_system = [nb for nb in notebooks if nb.title in target_titles]
    
    # 群組 2: 不在系統群組，且不在現有清單中的 (新增的)
    group_new = [nb for nb in notebooks if nb.title not in target_titles and nb.id not in existing_ids]
    
    # 群組 3: 其他（原本就有的）
    group_others = [nb for nb in notebooks if nb.title not in target_titles and nb.id in existing_ids]

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# NotebookLM 筆記本清單\n\n")
        f.write("以下是您目前所有 NotebookLM 筆記本的名稱與詳細資訊。已按您的需求分群排列。\n\n")
        
        f.write("## 📌 系統說明書與機組控制群組\n\n")
        f.write("| 筆記本名稱 | ID | 來源數量 | 建立時間 |\n")
        f.write("| :--- | :--- | :--- | :--- |\n")
        for nb in group_system:
            created = nb.created_at or "N/A"
            f.write(f"| {nb.title} | `{nb.id}` | {nb.source_count} | {created} |\n")
            
        if group_new:
            f.write("\n## 🆕 新增筆記本群組\n\n")
            f.write("| 筆記本名稱 | ID | 來源數量 | 建立時間 |\n")
            f.write("| :--- | :--- | :--- | :--- |\n")
            for nb in group_new:
                created = nb.created_at or "N/A"
                f.write(f"| {nb.title} | `{nb.id}` | {nb.source_count} | {created} |\n")

        f.write("\n## 📁 其他筆記本\n\n")
        f.write("| 筆記本名稱 | ID | 來源數量 | 建立時間 |\n")
        f.write("| :--- | :--- | :--- | :--- |\n")
        for nb in group_others:
            created = nb.created_at or "N/A"
            f.write(f"| {nb.title} | `{nb.id}` | {nb.source_count} | {created} |\n")
            
    print(f"✅ 已成功將 {len(notebooks)} 本筆記本資訊分群儲存至 {output_file}")
    if group_new:
        print(f"✨ 發現 {len(group_new)} 本新增筆記本！")

if __name__ == "__main__":
    print("正在從 NotebookLM 抓取最新筆記本資料...")
    notebooks = get_notebooks()
    export_to_markdown(notebooks)
