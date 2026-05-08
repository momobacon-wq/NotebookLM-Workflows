import sys
import time
from notebooklm_mcp.auth import load_cached_tokens
from notebooklm_mcp.api_client import NotebookLMClient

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

    # Only retrying the failed ones
    failed_notebooks = [
        ("Block1系統說明書", "744f4b71-c419-42a2-a8cd-82439b724f20"),
        ("機組控制系統DCS試運轉手冊", "bdc9db98-ed35-4247-9347-57099bf4ce02"),
        ("FWP中高壓飼水泵", "81154ac8-581c-4641-b872-169f3c671038"),
        ("CEP冷凝水泵", "8f4b2a8b-1c73-4437-b29e-e9fafda24853")
    ]

    query_text = "請在所有來源文件中搜尋是否有用到「Rosemount / Emerson：3051CFA/CFC/CFP、2051CFA/CFC/CFP 系列流量傳送器」的地方。如果有，請詳細列出其：1. 出現在哪個系統或設備？ 2. 具體用途為何？ 3. 相關的設備標籤 (Tag No.)。請以條列式清晰呈現。如果完全沒提到，請回答「未發現此系列設備」。"

    with open("rosemount_retry_result.md", "w", encoding="utf-8") as f:
        for title, nid in failed_notebooks:
            print(f"正在重試檢索: {title}...")
            f.write(f"## {title}\n\n")
            try:
                result = client.query(notebook_id=nid, query_text=query_text)
                if result and "answer" in result:
                    f.write(result["answer"] + "\n\n")
                else:
                    f.write("> 查詢傳回空結果。\n\n")
            except Exception as e:
                f.write(f"> 再次查詢發生錯誤: {e}\n\n")
            
            time.sleep(2)

    print("重試完成，結果已儲存至 rosemount_retry_result.md")

if __name__ == "__main__":
    main()
