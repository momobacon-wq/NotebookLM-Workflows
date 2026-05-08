import sys
import time
import json
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from notebooklm_tools.core.client import NotebookLMClient

def process_notebook(nb, tokens_data, query_text):
    client = NotebookLMClient(
        cookies=tokens_data.get("cookies", {}),
        csrf_token=tokens_data.get("csrf_token", ""),
        session_id=tokens_data.get("session_id", "")
    )
    
    try:
        result = client.query(notebook_id=nb.id, query_text=query_text)
        if result and "answer" in result:
            return nb.title, result["answer"], None
        else:
            return nb.title, "> 查詢傳回空結果。", None
    except Exception as e:
        return nb.title, None, str(e)

def main():
    auth_path = os.path.expanduser('~/.notebooklm-mcp/auth.json')
    if not os.path.exists(auth_path):
        print("未授權！找不到 ~/.notebooklm-mcp/auth.json")
        return

    with open(auth_path, "r", encoding="utf-8") as f:
        tokens_data = json.load(f)

    client = NotebookLMClient(
        cookies=tokens_data.get("cookies", {}),
        csrf_token=tokens_data.get("csrf_token", ""),
        session_id=tokens_data.get("session_id", "")
    )

    print("正在取得所有筆記本清單...", flush=True)
    try:
        notebooks = client.list_notebooks()
    except Exception as e:
        print(f"取得筆記本失敗: {e}", flush=True)
        return
    
    print(f"共找到 {len(notebooks)} 本筆記本。開始並行查詢...", flush=True)

    query_text = (
        "請在文件中尋找所有關於「GT」或「氣渦輪機」中「VA44-1」這顆閥的所有相關資料，並整理出其："
        "1. 系統或位置 2. 廠牌或型號 3. 功能、動作說明或控制邏輯 4. 其他規格、備註或任何重要資訊。"
        "請盡可能詳細說明。如果文件中完全沒有提到 VA44-1，請回答「無」。"
    )

    output_file = "gt_va44_1_result.md"
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# 所有筆記本 GT VA44-1 閥門尋找結果總覽\n\n")
        f.write("此報告針對所有 NotebookLM 的筆記本，查詢 GT (氣渦輪機) 的 VA44-1 閥相關資訊。\n\n")
        f.flush()
        
    completed_count = 0
    total = len(notebooks)
    
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_nb = {executor.submit(process_notebook, nb, tokens_data, query_text): nb for nb in notebooks}
        
        for future in as_completed(future_to_nb):
            nb = future_to_nb[future]
            completed_count += 1
            print(f"[{completed_count}/{total}] 已完成: {nb.title}", flush=True)
            
            title, answer, error = future.result()
            
            with open(output_file, "a", encoding="utf-8") as f:
                f.write(f"## {title}\n\n")
                if error:
                    f.write(f"> 查詢發生錯誤: {error}\n\n")
                else:
                    f.write(f"{answer}\n\n")

    print(f"查詢完成，結果已儲存至 {output_file}", flush=True)

if __name__ == "__main__":
    main()
