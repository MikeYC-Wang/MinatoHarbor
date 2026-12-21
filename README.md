# MinatoHarbor · 港町建設記録

> **Every contribution builds a harbor.**<br>
> 每一次提交，都讓這座港口更加繁榮。

[繁體中文](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

**MY CODING HARBOR** — 把過去一年的 GitHub 活動畫成基隆港。每一天是一塊土地，從石板路、木造町屋到亮著燈的港區辦公樓。四個街區用水道和橋連起來，旁邊的航海羅盤與語言儀表保留實際數字。

MinatoHarbor 使用 Python、GraphQL、原生 SVG 與 GitHub Actions。讀者只下載圖片，不需要 JavaScript、額外伺服器、第三方統計圖片或遠端字型。

## 日夜預覽

為了讓捲動更順暢，README 只載入靜態海圖。點擊整張圖或 **PLAY ANIMATION** 銘牌，另開的動畫會依瀏覽器日夜偏好和視窗寬度選擇版本。也可以用圖下方的連結指定主題。

### Morning Harbor · 朝の港

<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(max-width: 640px)" srcset="./profile-hud-light-mobile.svg">
  <img width="100%" src="./profile-hud-light.svg" alt="清晨的基隆港，點擊播放自適應動畫">
</picture></a>
</div>

▶ [日間動畫](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg) · [夜間動畫](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg)

### Harbor Lights · 夜の港

<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(max-width: 640px)" srcset="./profile-hud-dark-mobile.svg">
  <img width="100%" src="./profile-hud-dark.svg" alt="夜間的基隆港，點擊播放自適應動畫">
</picture></a>
</div>

▶ [日間動畫](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg) · [夜間動畫](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg) · 手機直式：[日間](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-mobile-animated.svg) / [夜間](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-mobile-animated.svg)

日間有海鷗和晨光，夜間有燈塔光束、窗燈和倒影。碼頭上藏著一隻戴紅圍巾的柴犬。兩個主題與手機版使用同一組資料和地塊座標。舊版 [profile-hud.svg](profile-hud.svg) 與桌面夜間版相同。

## GitHub Profile 引用

檔案位於 `main` 根目錄。請用以下完整片段替換個人 Profile README 的港口圖片；若是 Fork，請換掉擁有者和儲存庫名稱。GitHub 會把 SVG 當成圖片，必須保留外層 `<a>` 才能點圖播放。`picture` 依頁面媒體條件選圖，未支援時使用日間桌面版。

```html
<div align="center">
<a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg"><picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-mobile.svg">
  <source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-mobile.svg">
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark.svg">
  <img width="100%" src="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light.svg" alt="Minato Harbor — Play animation">
</picture></a>
<p align="center">
  <a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-light-animated.svg">▶ 朝の港 · Morning Harbor</a>
  &nbsp; | &nbsp;
  <a href="https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-dark-animated.svg">▶ 夜の港 · Harbor Lights</a>
</p>
</div>
```

只需要一張圖片時，原本的引用仍然有效：

```markdown
[![Minato Harbor — Play animation](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud.svg)](https://raw.githubusercontent.com/MikeYC-Wang/MinatoHarbor/main/profile-hud-auto-animated.svg)
```

## 安裝與本機開發

使用 Python 3.11 以上版本。在專案根目錄執行：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r src\requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

測試不需要連網。產生最新資料需要可讀取公開 GitHub GraphQL 資料的 Token。透過環境變數 `GH_PAT` 或 `GITHUB_TOKEN` 注入（前者優先），勿放入程式碼、命令歷史或版本控制。以下為 PowerShell 互動輸入範例：

```powershell
$env:HUD_USERNAME = "MikeYC-Wang"
$env:GH_PAT = [System.Net.NetworkCredential]::new("", (Read-Host "GitHub token" -AsSecureString)).Password
try { .\.venv\Scripts\python.exe src\generate_hud.py }
finally { Remove-Item Env:GH_PAT }
```

其他平台可在已設定環境變數的虛擬環境執行 `python -m pip install -r src/requirements.txt` 和 `python src/generate_hud.py`。每日更新會產生四張靜態圖、四張指定主題動畫、一張自適應動畫及一張舊網址相容的靜態圖。可直接用瀏覽器開啟，或用 `python -m unittest discover -s tests` 重跑測試。

## 自動更新

1. 在 Fork 啟用 Actions，確認預設分支為 `main`，並允許工作流程寫入儲存庫。若有分支保護，須依組織規則允許更新。
2. [MinatoHarbor Updater](.github/workflows/hud-updater.yml) 預設查詢儲存庫擁有者。在 Settings → Secrets and variables → Actions → Variables 設定 `HUD_USERNAME` 可覆寫。另請手動改掉下方品牌設定。
3. 預設使用 Actions 的 `GITHUB_TOKEN`。如受限於 API 權限或配額，可在 Secrets 設定 `GH_PAT`，僅授予讀取公開使用者與公開儲存庫所需權限，不需私人儲存庫或寫入權限。推送由工作流程自己的 `contents: write` 權限處理。
4. 在 Actions 選擇 **MinatoHarbor Updater → Run workflow**。之後每日 UTC 16:00（台北午夜）排程執行，實際啟動時間可能延遲。工作流程測試通過後才會生成並提交圖片。

所有版本在替換前先驗證 XML、唯一 ID、內部引用及每張不超過 1,000,000 bytes。API 錯誤、分頁異常或驗證失敗會以非零狀態結束，保留上次成功檔案，不把錯誤顯示為零。

## 架構與客製化

| 模組 | 用途 |
| --- | --- |
| [config.py](src/config.py) | 本機帳號、品牌、標題、地點、朱印、時區、圖表基準、建築分級、語言排除規則、功能與動畫開關 |
| [light.json](src/light.json) · [dark.json](src/dark.json) | 和紙、海面、山景、屋頂、窗戶、圖表、印章與語言名稱固定配色。新增語言可在兩份 `languages` 補色，未知名稱使用 `Other` |
| [github_client.py](src/github_client.py) → [activity.py](src/activity.py) | GitHub GraphQL v4、儲存庫與語言雙層分頁、日曆檢查、連續天數、星星及語言彙總 |
| [city.py](src/city.py) · [harbor.py](src/harbor.py) | 等角座標、景深排序、共用建築模板、山城、吊車、船隻、橋梁、燈塔與柴犬 |
| [printwork.py](src/printwork.py) · [instruments.py](src/instruments.py) | 印刷雙框、青海波、標題、航海日誌、羅盤及同心圓儀表 |
| [motion.py](src/motion.py) · [generate_hud.py](src/generate_hud.py) | 原生 CSS 動畫、桌面 1400 × 760、直式 640 × 1370、驗證與寫檔 |

`ANIMATED = False` 會讓 `-animated.svg` 也保持靜態；也可從 `MOTION` 移除 `ships`、`windows`、`chartEntrance` 等單項。動畫版遵循 `prefers-reduced-motion`，不播放時保留完整畫面。從 `FEATURES` 移除對應名稱可隱藏裝飾、圖表或頁尾欄位，不會自動重排版面。改完設定後需重新產生。

### 一天一地塊

將原始週次依序分成 13、13、13 和剩餘週數，排列為 2 × 2 街區。星期日為 0，首末週不補假日期。每塊保留 `data-date`、`data-count`、`data-level`、`data-week` 和 `data-weekday`。地塊依 `x+y` 由遠到近繪製，日期決定樣式；橋梁、松樹和地標不計入貢獻。

| 每日 Contributions | 建築 |
| --- | --- |
| 0 | 石板平台 |
| 1–3 | 木棧橋或棚屋 |
| 4–7 | 木造平房 |
| 8–12 | 商店、漁市或紅磚倉庫 |
| 13–20 | 日式町屋 |
| 21–30 | 大倉庫或港務辦公樓 |
| 31–50 | 工業倉庫 |
| 51 以上 | 地標塔樓，高度封頂 |

編輯 `BUILDINGS` 的最低次數、牆高及可選模板，保留 0 起始級距。修改造型請編輯 `city.py` 的 `building()`。不同貢獻數可能屬於同一級距，精確值保留在 SVG 地塊內。

### 統計定義與限制

- **總數與羅盤**：取 GitHub `contributionsCollection` 過去一年日曆及原始計數。羅盤的 Repositories 是有 Commit 貢獻的儲存庫數，不等於頁尾的公開庫存量。`AXES` 依序採 3000、100、100、100、50 為基準，半徑為 `min(1, log1p(數值) / log1p(基準))`。只縮放圖形，不是能力評分。
- **連續貢獻**：依 GitHub 回傳日期計算每日非零的連續天數。以設定時區的今天為準，今天未貢獻可從昨天起算。兩項都只涵蓋回傳的一年，不代表歷史最長紀錄。
- **Stars / Public Repositories**：加總自己擁有的所有公開儲存庫收到的 Stars，並計算公開儲存庫數，包含 Fork 及封存庫。不是自己按過的星星。
- **語言**：以公開庫的語言 Bytes 加總，預設排除 Fork、封存庫及 `EXCLUDE_REPOSITORIES` 列出的庫名。可調整 `EXCLUDE_FORKS`、`EXCLUDE_ARCHIVED`、`TOP_LANGUAGES`（1–5）。每環以所有納入語言為分母，取一位小數，不重新分配剩餘比例。沒有語言資料時顯示 N/A。
- **公開範圍**：不查詢私人儲存庫清單，不輸出庫名或提交訊息。GitHub 日曆總量可能包含個人設定允許顯示的匿名貢獻。請勿使用有不必要私人資料權限的 Token。
- **顯示差異**：GitHub 圖片快取、瀏覽器動畫支援及系統字型會影響呈現。手機需採用上方 `picture`，僅引用舊圖片不會自動換直式。高樓密集時可能遮住後排；GitHub 圖片模式不保證顯示地塊提示。

## 授權與素材

[MIT](LICENSE)。所有港景、圖示與紋樣均由本專案以 SVG 繪製，無外部圖片或嵌入字型。資料來源為 GitHub；執行依賴 [Requests](https://requests.readthedocs.io/) 和 Windows 的 [tzdata](https://pypi.org/project/tzdata/)。
