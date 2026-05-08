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

    notebooks = [
        ("[06] 全廠公用與輔助系統", "8b68354a-f154-4674-8a39-1585aaa2d9e6"),
        ("[03] 熱回收鍋爐", "9b136887-5341-42dc-a3e7-f4c57fd16e2a"),
        ("[01] 氣渦輪發電機", "190cb020-6dd3-4032-b591-f7bc44514766"),
        ("[02] 汽輪機", "1793643b-5b13-4afe-b52e-12b1ded5a433"),
        ("[02] 汽輪機2", "a5bed9b4-dbc1-4c4c-9825-2aa6dff8f0ef"),
        ("氨氮廢水傳送泵建築立面圖", "20be410b-ce23-41ce-b816-1028a73360c4")
    ]

    query_text = "請在所有來源文件中尋找有用到的流量計，並詳細列出其：1. 廠牌 2. 型號 3. 產地（製造國家或產地，例如美國、日本、德國等） 4. 用在哪？（系統、設備或位置）。請以條列式清晰呈現。如果某項資訊文件中未提及，請標註「未提及」。如果完全沒提到流量計，請回答「無」。"

    output_file = "new_group_flowmeters_result.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("# 流量計尋找結果報告 (新增群組)\n\n")
        f.write("此報告針對「流量計尋找筆記本群組」中的 6 本筆記本，查詢其流量計相關資訊。\n\n")
        
        for title, nid in notebooks:
            print(f"正在查詢: {title}...")
            f.write(f"## {title}\n\n")
            try:
                result = client.query(notebook_id=nid, query_text=query_text)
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
