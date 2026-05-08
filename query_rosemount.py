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

    notebooks = [
        ("GT系統說明書與技術規範", "65714863-bff8-49ae-bb10-20a7996bb62c"),
        ("ST冷凝器與飼水系統說明書", "2dd26e2c-0508-4f03-b978-758594263146"),
        ("HRSG系統說明書", "beaec985-dfac-4230-83bf-102b5ee36c83"),
        ("興達電廠燃氣更新計畫：系統操作與安裝手冊", "4c8b7011-d557-4929-a015-43c254e11d1a"),
        ("AI篩選全黑啟動_格蘭氣封", "17493116-4f28-4a35-89db-91dc3fd5ba99"),
        ("GT 專屬儀控系統說明書與技術規範", "4f994109-204a-41ba-9412-1112f8512b14"),
        ("ST汽輪機本體與蒸汽旁通說明", "feef238d-1813-4a10-bef2-6fe06910f4c4"),
        ("GT概念學習資料", "8b1e905f-10e7-4a69-8a3f-6fc36d913335"),
        ("GE燃氣發電系統自動程序控制說明文件", "672a973f-8746-4b92-9184-44e329e125e4"),
        ("Block1系統說明書", "744f4b71-c419-42a2-a8cd-82439b724f20"),
        ("機組控制系統DCS試運轉手冊", "bdc9db98-ed35-4247-9347-57099bf4ce02"),
        ("FWP中高壓飼水泵", "81154ac8-581c-4641-b872-169f3c671038"),
        ("CEP冷凝水泵", "8f4b2a8b-1c73-4437-b29e-e9fafda24853")
    ]

    query_text = "請在所有來源文件中搜尋是否有用到「Rosemount / Emerson：3051CFA/CFC/CFP、2051CFA/CFC/CFP 系列流量傳送器」的地方。如果有，請詳細列出其：1. 出現在哪個系統或設備？ 2. 具體用途為何？ 3. 相關的設備標籤 (Tag No.)。請以條列式清晰呈現。如果完全沒提到，請回答「未發現此系列設備」。"

    with open("rosemount_search_result.md", "w", encoding="utf-8") as f:
        f.write("# Rosemount 3051/2051 系列流量傳送器應用詳查\n\n")
        f.write("此報告針對「系統說明書與機組控制群組」中的 13 本筆記本，深入檢索 Rosemount 3051CFA/CFC/CFP 與 2051CFA/CFC/CFP 系列的應用細節。\n\n")
        
        for title, nid in notebooks:
            print(f"正在深入檢索: {title}...")
            f.write(f"## {title}\n\n")
            try:
                result = client.query(notebook_id=nid, query_text=query_text)
                if result and "answer" in result:
                    f.write(result["answer"] + "\n\n")
                else:
                    f.write("> 查詢傳回空結果。\n\n")
            except Exception as e:
                if "Authentication expired" in str(e):
                    print(f"警告: {title} 查詢時授權過期。")
                    f.write("> 查詢失敗：授權已過期，請重新執行 notebooklm-mcp-auth。\n\n")
                    break
                f.write(f"> 查詢發生錯誤: {e}\n\n")
            
            time.sleep(2)

    print("檢索完成，結果已儲存至 rosemount_search_result.md")

if __name__ == "__main__":
    main()
