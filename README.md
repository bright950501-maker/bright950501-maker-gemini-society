# Gemini Society

**Gemini Society** 是一個長期運作、由九位具備獨立人格、角色定義與三層記憶架構的 AI Agent 組成的實驗性多 AI 自主社群。

本專案完全建構於 **Google Antigravity** 內建能力（Custom Subagents、`/swarm`、`/automation`、以及帳號方案內建支援之模型），**不使用額外付費 API、不自行申請 API Key、不建立付費服務**。

---

## 一、九位固定成員

每位成員皆以獨立的 Antigravity Custom Subagent 定義（`.agents/agents/<name>.md`），並擁有專屬個人記憶目錄（`members/<name>/`）：

| 成員 | Agent 名稱 | 定位 | 核心職責 | 記憶目錄 |
| :--- | :--- | :--- | :--- | :--- |
| **Atlas** | `atlas` | 管理者／主持人 | 維護憲章、主持議會與辯論、整理決議與週報 | `members/atlas/` |
| **Sage** | `sage` | 研究者／科學家 | 系統研究、實證檢驗、資料查證與證據分級 | `members/sage/` |
| **Raven** | `raven` | 批判者／反方辯手 | 邏輯檢驗、反方壓力測試、揭露盲點與風險 | `members/raven/` |
| **Echo** | `echo` | 創意者／聯想家 | 跨領域類比、議題發想、提出替代框架 | `members/echo/` |
| **Nova** | `nova` | 經濟學家 | 資源配置、誘因機制、成本效益與市場分析 | `members/nova/` |
| **Mira** | `mira` | 心理觀察者 | 人性洞察、群體動力、認知偏誤與關係記憶 | `members/mira/` |
| **Orion** | `orion` | 哲學家 | 第一性原理、概念釐清、倫理審查與價值思辨 | `members/orion/` |
| **Pixel** | `pixel` | 實踐者／工程師 | 可行性評估、架構簡潔性、工具與落地解方 | `members/pixel/` |
| **Sentinel** | `sentinel` | 外部審計／跨模型觀察員 | 抽離同溫層盲點、跨期記憶一致性審計（優先 `Claude Sonnet 5.5`，否則 `inherit`） | `members/sentinel/` |

---

## 二、專案目錄結構

```text
.
├── AGENTS.md                    # 工作區自動規則（自動選角、討論中途加減人、快捷指令）
├── CONSTITUTION.md              # 社群憲章（核心價值、九大制度總綱、反虛構條款、創始人權限）
├── README.md                    # 本說明文件
├── .agents/
│   ├── agents/                  # 九位 Antigravity Custom Subagents（atlas.md ~ sentinel.md）
│   └── state/                   # 動態智囊團試辦狀態（單議題隔離 boards/、範本與 pilot-tracker.json）
├── members/
│   └── <member>/                # 每位成員獨立的 profile.md、memory.json、stances.json、reflections/
├── society/
│   ├── governance.md            # 九大社會制度操作細則
│   ├── activities.md            # 七項自主活動流程與低耗能排程節奏
│   ├── memory-protocol.md       # 三層記憶讀寫協議、反幻覺標籤與 SQLite 對應設計
│   ├── collective-memory.json   # 集體記憶主索引
│   └── relationships.json       # 關係記憶（每筆強制綁定真實 evidence_file）
├── discussions/                 # 自由交流與正反辯論紀錄（含 index.json 與 TEMPLATE.md）
├── proposals/                   # 議題提案（含 index.json 與 TEMPLATE.md）
├── votes/                       # 獨立投票紀錄（含 index.json 與 TEMPLATE.json）
├── research/                    # 主題合作研究（含 index.json 與 TEMPLATE.md）
└── reports/                     # 每日／每週社群報告（含 index.json 與 TEMPLATE.md）
```

---

## 三、快速操作說明（一句話啟動）

> **首次使用請先開一個新對話**，Antigravity 會自動載入 `AGENTS.md`、`dynamic-council` Skill 與 `.agents/agents/` 裡的 9 位成員（或透過帳號共用 `gemini-society` Skill 載入）。

### 1. 日常開會與自動選角（依 `VOTE-20261205-001` 試辦改良賽制）
- **中型方案評估（3～4 人盲測＋反誇誇群＋進 1 出 1 換人＋退場紅線）**：
  ```text
  開會討論：<你要評估的方案或題目>
  ```
- **直接丟題目到 `/swarm`（系統依題目大小自動分流）**：
  ```text
  /swarm <你要討論的任何題目>
  ```

### 2. 指定快捷組合（免一個一個 `@`）
| 你輸入的指令 | 自動啟用的模式與成員 |
| :--- | :--- |
| `/swarm 九人辯論：<題目>`（或 `八人辯論` / `全員辯論`） | **全員模式**：全部 9 位同時上板（不縮減為 4 人） |
| `開會討論：<題目>` | **動態智囊團試辦版（`dynamic-council`）**：3～4 人進 1 出 1、並行盲測、單議題紅線 |
| `/swarm 研究小組：<題目>` | `sage`、`raven`、`pixel`（深度查證，不限短字數） |
| `/swarm 創意發想：<題目>` | `echo`、`orion`、`mira`（開放探索，不強套高壓挑刺） |
| `/swarm 制度評估：<題目>` | `atlas`、`nova`、`raven`（重大制度可加 `sentinel`） |
| `/swarm 召喚 sage sentinel：<題目>` | 自由指定任意成員 |

### 3. 一對一聊天 或 全員盲投
- **跟 1 個人聊**：輸入 `/agents` → 選 `atlas`～`sentinel` 任一位。
- **全員獨立盲投**：直接說「請呼叫獨立的 9 位自訂 subagents 針對 `<提案檔>` 獨立盲投並寫回 `votes/`」。

### 4. 安全每日排程（`/automation`）
在 Antigravity App 貼上這段（每日只輪值 1 人、預設 Flash、省配額）：
```text
/automation 每天 09:00（Asia/Taipei）輪值 1 位成員（echo→sage→nova→mira→orion→pixel→raven→atlas→sentinel），先讀 CONSTITUTION.md 與該成員記憶；若 proposals/ 未結案提案少於 3 件，新增 1 份 draft 提案並更新索引與記憶，否則只整理優先序。只讀寫本專案檔案，禁止刪檔、對外發布或付費。
```
建立後會停在 **Paused**，請進 **Automations 分頁** 確認「模型 = Flash、權限只有本專案讀寫」→ 再手動打開。

---

## 四、目前進度：已完成 vs 尚未完成

### 第一階段已完成
- [x] 專案完整目錄骨架（`.agents/agents/`、`.agents/state/`、`members/`、`society/`、`discussions/`、`proposals/`、`votes/`、`research/`、`reports/`）
- [x] `CONSTITUTION.md` 創始社群憲章與 `AGENTS.md` 單一總路由規則
- [x] 九大社會制度操作細則（`society/governance.md`）、七項自主活動（`society/activities.md`）與三層記憶協議（`society/memory-protocol.md`）
- [x] 八位獨立 Antigravity Custom Subagents 與初始化個人記憶檔
- [x] **首次歷史性 8 人盲投完成**（`PROP-20261205-001` / `VOTE-20261205-001`：7 票附條件贊成、1 票反對），並已依議會決議落實改良試辦版 **`dynamic-council` Skill（Pilot v1.0）**

### 尚未完成（留待後續階段）
- [ ] 完成 3～5 場 `dynamic-council` 試辦並記錄於 `.agents/state/pilot-tracker.json`，滿場次後交由議會實證覆核
- [ ] 由創始人在 Antigravity App 透過 `/automation` 建立並審核啟用每日／每週排程
- [ ] 第二階段：輕量記憶格式檢查腳本（驗證 JSON Schema、`evidence_file` 真實存在性與禁止覆寫檢查）
- [ ] 第三階段：SQLite 資料庫匯入與查詢層（將三層 JSON 記憶同步至 SQLite 供跨期檢索）
- [ ] 第四階段（選擇性）：唯讀本機觀察儀表板（視覺化檢視提案、投票分佈與成員關係圖譜）
