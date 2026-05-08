import sys
from notebooklm_mcp.auth import load_cached_tokens
from notebooklm_mcp.api_client import NotebookLMClient

def main():
    tokens = load_cached_tokens()
    if not tokens:
        print("未授權！")
        return

    client = NotebookLMClient(
        cookies=tokens.cookies,
        csrf_token=tokens.csrf_token,
        session_id=tokens.session_id
    )

    notebook_id = "cc20b842-84e8-4da4-b4cb-ce692dfe1d9d"
    notebook_name = "新竹高島縱走：魔幻杉林與雲海全攻略 (深搜新增22份慶功宴來源)"
    query_text = "你剛剛透過Deep Research匯入了22份全新的資料，主要針對『高島縱走下山慶功宴、新竹尖石鄉與內灣老街的美食餐廳』。請仔細比對這些新資料，為我的6人(3對夫妻)登山團推薦3間最適合的慶功宴餐廳。包含但不限於：1. 必吃的特色料理(如鱘龍魚、客家菜等)。2. 具體推薦這間餐廳的原因(例如：有附設溫泉、景觀極佳、停車方便、或網評極高)。3. 餐廳的概略位置與距離登山口的順路程度。請盡量提供具體細節與網路上查到的最新評價(2025/2026年)。"

    try:
        print(f"正在查詢: {notebook_name}...")
        result = client.query(notebook_id=notebook_id, query_text=query_text)
        if result and "answer" in result:
            with open("c:\\Users\\bacon\\Desktop\\AntigravityProject\\kaohiking\\notebooklm_hiking_result.md", "w", encoding="utf-8") as f:
                f.write(f"# {notebook_name} \n\n")
                f.write(result["answer"] + "\n")
            print("查詢成功，結果已儲存至 notebooklm_hiking_result.md")
        else:
            print("查詢傳回空結果。")
    except Exception as e:
        print(f"查詢發生錯誤: {e}")

if __name__ == "__main__":
    main()
