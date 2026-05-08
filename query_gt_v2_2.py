import sys
import time
from notebooklm_tools.core.auth import load_cached_tokens
from notebooklm_tools.core.client import NotebookLMClient

def main():
    tokens = load_cached_tokens()
    if not tokens:
        print("未授權！請先執行 notebooklm-mcp-auth")
        return

    client = NotebookLMClient(
        cookies=tokens.cookies,
        csrf_token=tokens.csrf_token,
        session_id=tokens.session_id
    )

    print("正在取得所有筆記本清單...")
    try:
        notebooks = client.list_notebooks()
    except Exception as e:
        print(f"取得筆記本失敗: {e}")
        return
    
    print(f"共找到 {len(notebooks)} 本筆記本。開始逐一查詢...")

    query_text = (
        "請在所有來源文件中尋找有關『GT (氣渦輪機)』中『V2-2』這顆閥的相關資料，並詳細列出其："
        "1. 系統或位置 2. 廠牌或型號 3. 功能或動作說明 4. 其他規格或備註。"
        "請以條列式清晰呈現。如果文件中未提及任何有關 V2-2 閥的資訊，請直接回答「無」。"
    )

    output_file = "gt_v2_2_valve_result.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# GT V2-2 閥門查詢結果\n\n")
        f.write("此報告針對所有 NotebookLM 的筆記本，查詢 GT (氣渦輪機) 的 V2-2 閥相關資訊。\n\n")
        
        for nb in notebooks:
            print(f"正在查詢: {nb.title} ...")
            f.write(f"## {nb.title}\n\n")
            try:
                result = client.query(notebook_id=nb.id, query_text=query_text)
                if result and "answer" in result:
                    f.write(result["answer"] + "\n\n")
                else:
                    f.write("> 查詢傳回空結果。\n\n")
            except Exception as e:
                f.write(f"> 查詢發生錯誤: {e}\n\n")
            
            time.sleep(2)

    print(f"查詢完成，結果已儲存至 {output_file}")

if __name__ == "__main__":
    main()
