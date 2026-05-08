import sys
import time
import json
import os
from notebooklm_tools.core.client import NotebookLMClient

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
    
    print(f"共找到 {len(notebooks)} 本筆記本。開始逐一查詢...", flush=True)

    query_text = (
        "請在文件中尋找所有關於「idln tuning」或「IDLN tuning」的相關資料，並整理出其定義、步驟、參數、注意事項、應用場景及任何其他重要資訊。"
        "請盡可能詳細說明。如果文件中完全沒有提到，請回答「無」。"
    )

    output_file = "idln_tuning_result.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# 所有筆記本 IDLN Tuning 尋找結果總覽\n\n")
        f.write("此報告針對所有 NotebookLM 的筆記本，查詢 IDLN tuning 相關資訊。\n\n")
        f.flush()
        
        for idx, nb in enumerate(notebooks):
            print(f"[{idx+1}/{len(notebooks)}] 正在查詢: {nb.title} ...", flush=True)
            f.write(f"## {nb.title}\n\n")
            try:
                result = client.query(notebook_id=nb.id, query_text=query_text)
                if result and "answer" in result:
                    f.write(result["answer"] + "\n\n")
                    print("-> 完成", flush=True)
                else:
                    f.write("> 查詢傳回空結果。\n\n")
                    print("-> 空結果", flush=True)
            except Exception as e:
                f.write(f"> 查詢發生錯誤: {e}\n\n")
                print(f"-> 錯誤: {e}", flush=True)
            
            f.flush()
            time.sleep(2)

    print(f"查詢完成，結果已儲存至 {output_file}", flush=True)

if __name__ == "__main__":
    main()
