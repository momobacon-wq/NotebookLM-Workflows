---
description: 透過 NotebookLM 查詢特定資訊（例如廠牌、型號、產地等）並儲存結果
---

這套流程說明如何透過 `notebooklm-mcp-cli` 及 `notebooklm_tools`，自動向 NotebookLM 的特定筆記本群組批次提問，並儲存為 Markdown 結果。

### 1. 確保相關套件與 Import 正確
請確認你的 Python 腳本（例如 `query_new_group.py`）上方使用的是 `notebooklm_tools` 而非舊版的 `notebooklm_mcp`。

```python
import sys
import time
from notebooklm_tools.core.auth import load_cached_tokens
from notebooklm_tools.core.client import NotebookLMClient
```

### 2. 設定精準的提示詞 (Prompt)
將你想要搜尋的欄位寫明在 `query_text`，並明確告訴它當「找不到」時該怎麼做，以提高萃取品質：

```python
query_text = (
    "請在所有來源文件中尋找有用到的流量計，並詳細列出其："
    "1. 廠牌 2. 型號 3. 產地（製造國家或產地，例如美國、日本、德國等） 4. 用在哪？（系統、設備或位置）。"
    "請以條列式清晰呈現。如果某項資訊文件中未提及，請標註「未提及」。如果完全沒提到流量計，請回答「無」。"
)
```

### 3. NotebookLM 登入與憑證授權
在執行查詢腳本前，必須先確保你的 NotebookLM 授權未過期。請執行 `nlm login`，這會開啟 Chrome 視窗自動幫你重新登入。
// turbo
nlm login

### 4. 執行批次查詢腳本
登入成功後，就可以用系統預設 Python 執行你的查詢腳本。
// turbo
py query_new_group.py

### 5. 檢視與優化結果
腳本執行期間每隔2秒會送出一次 Query（以避免被 NotebookLM 阻擋）。執行完畢後，開啟專案內的結果檔（如 `new_group_flowmeters_result.md`），若發現有未定義到的特殊關鍵字，可再回到步驟 2 微調你的提示詞。
