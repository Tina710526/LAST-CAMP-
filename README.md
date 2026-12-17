# LAST CAMP｜荒島七日生存計畫
第一版可操作原型，包含 P01～P09 九個介面與 Colab 核心玩法。

- `last_camp_prototype.html`：完整前端互動原型，可直接瀏覽器開啟。
- `notebooks/LAST_CAMP_Colab.ipynb`：Google Colab + Gradio 核心玩法。
- `src/game_engine.py`：可獨立使用的 Python 遊戲引擎。

P01 開始畫面、P02 角色設定、P03 生存營地、P04 探索地圖、P05 背包、P06 製作台、P07 事件日誌、P08 NPC 對話、P09 結局。

## Colab
上傳 notebook 至 Google Colab，執行「執行階段 → 全部執行」，最後點選 Gradio 分享連結。

## GitHub Pages
將 HTML 檔改名為 `index.html` 放在 GitHub Pages 專案根目錄。GitHub Pages 只託管靜態網站；Python/Gradio 後端需在 Colab 或 Hugging Face Spaces 執行。

## 目前限制
NPC 聲音使用瀏覽器 Web Audio 合成短促電子擬聲，不是真人配音，也不複製動森音源。這是第一版課堂原型；AI 指令分類模型、完整美術、存檔和更深入劇情可在下一階段補上。

## 本輪測試修正
- 修正 P06 製作配方按鈕的參數產生錯誤，避免製作台初始化時 JavaScript 中斷。
- 角色專長選擇會即時更新顯示。
- 無論先製作求救信號架或先到信號山頂，只要兩項條件完成就會觸發獲救結局。
- Python 引擎補上獲救狀態與結局判斷。
