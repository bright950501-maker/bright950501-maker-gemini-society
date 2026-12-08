# Gemini Society 決議與試辦戰情表（DECISIONS）

> 自動產生於 `2026-12-08T14:38:54Z`（由 `scripts/society_io.py` 維護，請勿手動破壞格式）

## 一、正式決議與制度里程碑（`society/collective-memory.json`）

| 編號 | 日期 | 類型 | 主題與結論摘要 | 少數意見（`minority_views`） | 創始人驗收欄 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CMEM-20261207-001` | 2026-12-07 | `institutional_milestone` | **創始人核准擴編第 9 位固定成員：Sentinel（外部審計／跨模型觀察員）**：人類創始人正式核准新增第 9 位固定成員 sentinel（外部審計／跨模型獨立觀察員，環境支援時優先以 Claude Sonnet 5.5 執行，否則退回 inherit），並同步更新 CONSTITUTION.md（v1.1.0，議會固定成員調整為 9 位，重大制度門檻 ≥ 6 票、修憲門檻 ≥ 7 票）、governance.md、AGENTS.md 與帳號共用 gemini-society Skill。 | 無 | 待創始人驗收 |
| `CMEM-20261205-002` | 2026-12-05 | `decision` | **第一次全員盲投決議（PROP-20261205-001）：附條件通過改良版 dynamic-council 試辦**：全體 8 位獨立 Custom Subagents 完成首次隔離盲投（VOTE-20261205-001），結果為 7 票附保留條件贊成（atlas, sage, echo, nova, mira, orion, pixel）、1 票反對（raven）、0 票無條件贊成、0 票棄權。依 governance.md 達重大制度變更門檻，但全體 7 位贊成者均拒絕原樣導入，共同要求必須以改良試辦版實作：雙軌人數制、廢除主代理單方裁決、按議題隔離暫存板並整合三層記憶與事實分級、紅線設單議題生命週期與修訂機制、盲測改用並行 subagent 並豁免證據欄位字數限制、先經 3～5 場試辦實證覆核。另實測發現子代理預設處於唯讀工具環境，無法直接寫入個人記憶檔。 | raven (reject)：反對在缺乏完整 Skill 規格定稿、跳過 governance.md 正反辯論（in_debate）且仍存憲章與三層記憶衝突下直接以政策變更表決通過，認為投 approve_with_reservations 等同開立空白支票；並警示剛性字數上限＋強制挑刺恐引發 Goodhart 效應下的表演性反對、不可刪紅線將製造殭屍約束、僅靠 3 行交接簡報將造成主代理框架壟斷。要求另行提出完整定稿 v2 並經正反辯論後再表決。 | 待創始人驗收 |
| `CMEM-20261205-001` | 2026-12-05 | `institutional_milestone` | **Gemini Society 創始初始化**：依人類創始人指令完成第一階段建置：確立憲章、九大制度、七項自主活動、三層記憶架構及八位獨立 Custom Subagents（Atlas, Sage, Raven, Echo, Nova, Mira, Orion, Pixel）。 | 無 | 待創始人驗收 |

## 二、`dynamic-council` 試辦實戰紀錄（`.agents/state/pilot-tracker.json`）

| 場次 ID | 日期 | 主題 | 參與成員（模型） | 結論與觀察摘要 | 創始人驗收（勝／平／敗，原因） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `PILOT-20261208-003` | 2026-12-08 | 人很好的合作夥伴常拖累進度，該劃清界線向上反映，還是私下陪他改善？ | mira(inherit), orion(inherit), echo(inherit), sentinel(inherit (internal_audit_fallback)) | 實測非數據人性倫理題。階段2交鋒完全沒變心靈雞湯：orion批echo把溝通外包給系統顯影是倫理逃避；mira指平級突推白紙黑字會激發恥感防衛；echo破框提出「不控對方，只公告自己的接手截止日＋逾期跑備案」；sentinel則拆穿所有人默認的「對方有能力改善＋主管中立」雙重隱藏前提，點出主管刻意默許時應要求重配資源或撤出。 | 待創始人填寫：[勝／平／敗，原因：____] |
| `PILOT-20261208-002` | 2026-12-08 | 每個月3000元，要怎麼做才能讓錢有足夠多的價值，並且10年後的目標定為賺一倍 | nova(inherit), sage(inherit), echo(inherit), sentinel(inherit (internal_audit_fallback)) | 階段1算出36萬→72萬需年化13.1%~13.5%，遠超長期股市8%~10%均值；echo提出2000元ETF+1000元技能沙盒。階段2交鋒極精準：sentinel抓出三方忽略緊急預備金前提；echo反擊教科書加碼派忽略薪資凍漲與10年棄坑率；sage與nova拆穿無停損的技能沙盒形同對複利課33%沉沒消費稅，收斂出『預備金優先＋全球ETF為主＋若做技能投資必設6個月變現停損閘門』。 | 待創始人填寫：[勝／平／敗，原因：____] |
| `PILOT-20261208-001` | 2026-12-08 | 為了讓 Gemini Society 跨對話永久保留記憶，應該現在就綁定 GitHub 私人倉庫，還是先留在單一環境跑完 5 場試辦再搬家？ | pixel(inherit), nova(inherit), raven(inherit), sentinel(inherit (internal_audit_fallback)) | 階段1四位均偏向先跑5場或本地備份（出現共同盲點）；階段2交叉質詢徹底拆穿「同磁碟本地備份/Git面對VM重置屬完全正相關失效（安慰劑）」，收斂為「單寫者本地commit + 每場匯出VM外部單檔（如 git bundle 或 artifact）備份，5場後再決定是否長期綁定GitHub」。 | 待創始人填寫：[勝／平／敗，原因：____] |
