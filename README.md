# Pipeline-Deck

## 入口

[專案索引](MASTER_INDEX.md) · [文件就緒度](docs/document-readiness.md) · [掃描器](scripts/scan_ecosystem_pipelines.py)

## 專案說明

跨生態系 GitHub Actions 排程、數據萃取管道、GitOps 同步任務與雲端自動化引擎觀測中樞。

---

## Deck Family

公開導覽由每日清冊產生。授權入口需先解鎖，再依 GitHub 權限開啟。

<!-- DECK_START -->

| Deck | Family | Links |
| --- | --- | --- |
| UX-Deck | DevOps | [Portal](https://wenchiehlee-ux.github.io/UX-Deck/) · [Repo](https://github.com/wenchiehlee-ux/UX-Deck) |
| Skill-Deck | DevOps | [Portal](https://wenchiehlee.github.io/skills/) · [Repo](https://github.com/wenchiehlee/skills) |
| Analytics-Deck | DevOps | [Portal](https://wenchiehlee.github.io/Analytics-Deck/) · [Repo](https://github.com/wenchiehlee/Analytics-Deck) |
| Pipeline-Deck | DevOps | [Portal](https://wenchiehlee.github.io/Pipeline-Deck/) · [Repo](https://github.com/wenchiehlee/Pipeline-Deck) |
| Llm-Deck | DevOps | [Portal](https://wenchiehlee.github.io/llm/) · [Repo](https://github.com/wenchiehlee/llm) |
| Docker-Deck | DevOps | [Portal](https://wenchiehlee.github.io/dockers/) · [Repo](https://github.com/wenchiehlee/dockers) |
| Data-Deck | Investment | [授權入口](https://wenchiehlee.github.io/Pipeline-Deck/#data-deck) |

<!-- DECK_END -->

---

<!-- PIPELINE_SUMMARY_START -->
## 🌐 全域工作流程、發布門戶與資安遙測統計 (Ecosystem Telemetry)

> **全域統計**：涵蓋 **8 大核心組織**，共有 **121 個活躍儲存庫**（排除已封存庫），其中 **82 個儲存庫** 具備自動化工作流，累計運行 **267 個工作流程 YAML 檔案**、**21 個發布門戶（GitHub Pages 18 + Synology 3）**，以及 **75 個啟用全方位資安防護庫**。（自動掃描更新於：`2026-12-30 02:31:56 UTC`）
>
> 🎯 **北極星核心維運指標 (North Star Quartet)**：**`267 / 82 / 9 / 2`**（**267** 個工作流程 YAML · **82** 個活躍 Actions 庫 · **9** 個嚴重警報 · **2** 個異常警告）

### 📊 組織工作流程、Pages 與資安分佈總覽

| 組織 / 帳號 (`Owner`) | 活躍儲存庫數 | 具備 Actions 的 Repo | 工作流程 YAML 數 | Pages 發布站點 | 資安防護啟用庫 | 待處置警報總數 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| [`ZhongZheng782`](https://github.com/ZhongZheng782) | 34 | 23 | **115** | 2 | 5 | **17** |
| [`wenchiehlee`](https://github.com/wenchiehlee) | 33 | 29 | **69** | 9 | 29 | **5** |
| [`wenchiehlee-money`](https://github.com/wenchiehlee-money) | 32 | 15 | **46** | 4 | 23 | **3** |
| [`wenchiehlee-investment`](https://github.com/wenchiehlee-investment) | 16 | 13 | **30** | 1 | 16 | 0 |
| [`wenchiehlee-ux`](https://github.com/wenchiehlee-ux) | 1 | 1 | **1** | 1 | 1 | 0 |
| [`wenchiehlee-alert`](https://github.com/wenchiehlee-alert) | 0 | 0 | **0** | 0 | 0 | 0 |
| [`wenchiehlee-life`](https://github.com/wenchiehlee-life) | 2 | 0 | **0** | 1 | 1 | 0 |
| [`WJLEE1020`](https://github.com/WJLEE1020) | 3 | 1 | **6** | 0 | 0 | 0 |
| **全域總計** | **121** | **82** | **267 個 YAML** | **21 門戶（Pages 18 + Synology 3）** | **75 庫** | **25 處** |

---

### 🚨 常態排程健康度與連續失敗監測 (Scheduled Consecutive Failures)

- **常態排程監測總數**：`78` 個工作流程
- **🚨 嚴重警報（連續失敗 ≥ 4 次）**：`9` 個
- **⚠️ 異常警告（連續失敗 1~3 次）**：`2` 個
- **🟢 正常運行（最新一次執行成功）**：`67` 個
- **恢復判定**：排程 workflow 的排程、push 或手動執行中，較新的成功會清除先前連續失敗。

#### 🔴 嚴重警報：常態排程連續失敗 ≥ 4 次清單

| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |
|---|---|---|---|:---:|:---:|---|:---:|
| 1 | [wenchiehlee-money/My-TW-Coverage](https://github.com/wenchiehlee-money/My-TW-Coverage) | Daily Update Financials & Valuation | `daily_update.yml` | **38 次** | `❌❌❌❌` | `2026-12-30T01:14:09` | [Run ↗](https://github.com/wenchiehlee-money/My-TW-Coverage/actions/runs/52652745795) |
| 2 | [wenchiehlee-money/ChatGPT](https://github.com/wenchiehlee-money/ChatGPT) | Update ChatGPT content manifest | `update-content-manifest.yml` | **12 次** | `❌❌❌❌` | `2026-12-30T00:23:01` | [Run ↗](https://github.com/wenchiehlee-money/ChatGPT/actions/runs/52645214054) |
| 3 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | Daily Watchlists | `daily-watchlists.yml` | **6 次** | `❌❌❌❌` | `2026-12-30T02:00:00` | [Run ↗](https://github.com/wenchiehlee-money/TW-institutional-research/actions/runs/52659090138) |
| 4 | [wenchiehlee-money/TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | Daily Data Gap Scan | `daily-gap-scan.yml` | **5 次** | `❌❌❌❌` | `2026-12-29T09:15:32` | [Run ↗](https://github.com/wenchiehlee-money/TAIEX.TW/actions/runs/52489182098) |
| 5 | [wenchiehlee-money/TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | Update README Status | `update-readme.yml` | **5 次** | `❌❌❌❌` | `2026-12-29T08:34:36` | [Run ↗](https://github.com/wenchiehlee-money/TAIEX.TW/actions/runs/52482780045) |
| 6 | [wenchiehlee-money/TW-Margin-Monitor](https://github.com/wenchiehlee-money/TW-Margin-Monitor) | Daily margin monitoring | `daily.yml` | **5 次** | `❌❌❌❌` | `2026-12-29T04:47:11` | [Run ↗](https://github.com/wenchiehlee-money/TW-Margin-Monitor/actions/runs/52451344264) |
| 7 | [wenchiehlee-money/TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | Daily LLM Triage | `daily-llm-triage.yml` | **5 次** | `❌❌❌❌` | `2026-12-29T09:51:20` | [Run ↗](https://github.com/wenchiehlee-money/TW-institutional-investment-theses/actions/runs/52495020643) |
| 8 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | Daily LLM Triage | `daily-llm-triage.yml` | **5 次** | `❌❌❌❌` | `2026-12-29T09:19:08` | [Run ↗](https://github.com/wenchiehlee-money/TW-institutional-research/actions/runs/52489773069) |
| 9 | [wenchiehlee-money/biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | Check Data Health | `check-data-health.yml` | **4 次** | `❌❌❌❌` | `2026-12-29T11:27:32` | [Run ↗](https://github.com/wenchiehlee-money/biztrends.TW/actions/runs/52510752350) |

#### 🟡 異常警告：常態排程最新一次失敗（連續失敗 1~3 次）

| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |
|---|---|---|---|:---:|:---:|---|:---:|
| 1 | [ZhongZheng782/YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | Daily channel fetch | `daily-channel-fetch.yml` | **1 次** | `❌✅✅✅` | `2026-12-29T23:28:21` | [Run ↗](https://github.com/ZhongZheng782/YoutubeAudio.Fetch/actions/runs/52636924594) |
| 2 | [wenchiehlee-money/biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | Update Cycle Indices | `update_indices.yml` | **1 次** | `❌` | `2026-12-28T09:19:56` | [Run ↗](https://github.com/wenchiehlee-money/biztrends.TW/actions/runs/52264847011) |

#### ⚙️ Runner 環境告警（Node.js 棄用 / Runner 映像 / Action 設定）

- **Runner 環境告警**：`0` 筆，影響 `0` 個儲存庫 / `0` 個排程工作流程

> ✅ **常態排程最新一次執行中未偵測到任何 Runner 環境告警。**

#### 📋 腳本執行告警與失敗（工作流程執行期 Job Annotations）

- **腳本執行告警／失敗**：`40` 筆，影響 `17` 個儲存庫 / `28` 個排程工作流程

| # | 告警等級 | 訊息內容 | 出現次數 | 受影響儲存庫數 |
|---|:---:|---|:---:|:---:|
| 1 | ⚠️ warning | Runner Version 2.338.0 will no longer be able to run jobs on January 4, 2027, please update your runner version. | 19 | 9 |
| 2 | 🔴 failure | The job was not started because recent account payments have failed or your spending limit needs to be increased. Please check the 'Billing & plans' section in your settings | 9 | 6 |
| 3 | 🔴 failure | Process completed with exit code 1. | 5 | 2 |
| 4 | 🔴 failure | Command failed: git push https://***@github.com/wenchiehlee-money/biztrends.TW.git --force
remote: 
remote: GitHub found 1 vulnerability on wenchiehlee-money/biztrends.TW's default branch (1 moderate). To find out more, visit:        
remote:      https://github.com/wenchiehlee-money/biztrends.TW/security/dependabot/52        
remote: 
To https://github.com/wenchiehlee-money/biztrends.TW.git
 ! [remote rejected] main -> main (cannot lock ref 'refs/heads/main': is at ac772c0d94770c43e8e378575811cbaa157b95d7 but expected 1720c6ba969a46da1b1ed48db63b8903b7839bd7)
error: failed to push some refs to 'https://github.com/wenchiehlee-money/biztrends.TW.git'
 | 1 | 1 |
| 5 | 🔴 failure | Command failed: git push https://***@github.com/wenchiehlee-money/biztrends.TW.git --force
remote: fatal error in commit_refs_rules        
To https://github.com/wenchiehlee-money/biztrends.TW.git
 ! [remote rejected] main -> main (fatal error in commit_refs_rules
)
error: failed to push some refs to 'https://github.com/wenchiehlee-money/biztrends.TW.git'
 | 1 | 1 |
| 6 | ⚠️ warning | fetch timed out after 240s for jimainotebook; skipping for this run | 1 | 1 |
| 7 | ⚠️ warning | fetch timed out after 240s for themarketmemo-playlist:UC0SDKT4nH1JRYfPsAJV02yQ; skipping for this run | 1 | 1 |
| 8 | ⚠️ warning | fetch timed out after 240s for themarketmemo-playlist:UCZyTcQHJGKkGeotf0vWA7Rg; skipping for this run | 1 | 1 |
| 9 | ⚠️ warning | fetch timed out after 240s for themarketmemo-playlist:UCg9lyHcJi4igB83EU5mwbSw; skipping for this run | 1 | 1 |
| 10 | ⚠️ warning | keyframe extraction failed for fubonsec_4Nf_LrVXyFg after retries, will retry on next run | 1 | 1 |

---

### 🌐 線上發布門戶觀測 (Deployment Portals)

- **門戶站點總數**：`21`（GitHub Pages `18` + Synology `3`）
- **GitHub Pages 站點數**：`18` 個
- **🟢 正常發布門戶**：`21` 個（全部 Pages + Synology）
- **🔴 建置異常 (`errored`)**：`0` 個
- **⚪ 進行中/待部署 (`other`)**：`0` 個

#### 🌐 線上發布站點清單（21）

| # | 發布平台 | 組織 / 儲存庫 | UX 意象與定位 (UX-Deck) | 線上網址 / 部署目標 | 發布狀態 | 部署流程 | 可見性 |
|---:|---|---|---|---|:---:|:---:|:---:|
| 1 | GitHub Pages | [wenchiehlee-investment/wenchiehlee-investment.github.io](https://github.com/wenchiehlee-investment/wenchiehlee-investment.github.io) | 💼 投資機構 (`投資組織官方入口`) | [https://wenchiehlee-investment.github.io/](https://wenchiehlee-investment.github.io/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 2 | GitHub Pages | [wenchiehlee-life/wenchiehlee-life.github.io](https://github.com/wenchiehlee-life/wenchiehlee-life.github.io) | 🌱 人文生活 (`生活組織官方門戶`) | [https://wenchiehlee-life.github.io/](https://wenchiehlee-life.github.io/) | 🟢 正常 (built) | `legacy` | 🌍 公開 |
| 3 | GitHub Pages | [wenchiehlee-money/GoogleAlertManager](https://github.com/wenchiehlee-money/GoogleAlertManager) | 🐦 破曉警報鳥 (`SaaS 情報過濾雷達`) | [https://wenchiehlee-money.github.io/GoogleAlertManager/](https://wenchiehlee-money.github.io/GoogleAlertManager/) | 🟢 正常 (built) | `legacy` | 🌍 公開 |
| 4 | GitHub Pages | [wenchiehlee-money/InvestorConference](https://github.com/wenchiehlee-money/InvestorConference) | 🦅 領航雄鷹 (`法人說明會與 IR 庫`) | [https://wenchiehlee-money.github.io/InvestorConference/](https://wenchiehlee-money.github.io/InvestorConference/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 5 | GitHub Pages | [wenchiehlee-money/My-TW-Coverage](https://github.com/wenchiehlee-money/My-TW-Coverage) | 🦉 拍拍翅萌萌鴞 (`台股個股深度調研`) | [https://wenchiehlee-money.github.io/My-TW-Coverage/](https://wenchiehlee-money.github.io/My-TW-Coverage/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 6 | GitHub Pages | [wenchiehlee-money/VIX](https://github.com/wenchiehlee-money/VIX) | 🦢 幾何黑天鵝 (`全球波動率黑天鵝雷達`) | [https://wenchiehlee-money.github.io/VIX/](https://wenchiehlee-money.github.io/VIX/) | 🟢 正常 (built) | `legacy` | 🌍 公開 |
| 7 | GitHub Pages | [wenchiehlee-ux/UX-Deck](https://github.com/wenchiehlee-ux/UX-Deck) | 🦌 幾何靈鹿 (`UX 設計系統中樞`) | [https://wenchiehlee-ux.github.io/UX-Deck/](https://wenchiehlee-ux.github.io/UX-Deck/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 8 | GitHub Pages | [wenchiehlee/Analytics-Deck](https://github.com/wenchiehlee/Analytics-Deck) | 📊 觀測航線 (`全端點流量遙測中樞`) | [https://wenchiehlee.github.io/Analytics-Deck/](https://wenchiehlee.github.io/Analytics-Deck/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 9 | GitHub Pages | [wenchiehlee/dockers](https://github.com/wenchiehlee/dockers) | 🐳 貨櫃藍鯨 (`Docker 映像目錄與部署`) | [https://wenchiehlee.github.io/dockers/](https://wenchiehlee.github.io/dockers/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 10 | GitHub Pages | [wenchiehlee/llm](https://github.com/wenchiehlee/llm) | 🧠 智慧大腦 (`LLM 多模型智能路由庫`) | [https://wenchiehlee.github.io/llm/](https://wenchiehlee.github.io/llm/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 11 | GitHub Pages | [wenchiehlee/mkdocs](https://github.com/wenchiehlee/mkdocs) | 📚 知識基底 (`工程技術文件中心`) | [https://wenchiehlee.github.io/mkdocs/](https://wenchiehlee.github.io/mkdocs/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 12 | GitHub Pages | [wenchiehlee/mkdocs-investment](https://github.com/wenchiehlee/mkdocs-investment) | 🐂🐻 幾何狂牛/守護熊 (`大盤資產配置與避險`) | [https://wenchiehlee.github.io/mkdocs-investment/](https://wenchiehlee.github.io/mkdocs-investment/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 13 | GitHub Pages | [wenchiehlee/mkdocs-life](https://github.com/wenchiehlee/mkdocs-life) | 🦌 幾何林鹿 (`溫潤人文生活誌`) | [https://wenchiehlee.github.io/mkdocs-life/](https://wenchiehlee.github.io/mkdocs-life/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 14 | GitHub Pages | [wenchiehlee/Pipeline-Deck](https://github.com/wenchiehlee/Pipeline-Deck) | ⚙️ 齒輪引擎 (`CI/CD 與自動化管道中樞`) | [https://wenchiehlee.github.io/Pipeline-Deck/](https://wenchiehlee.github.io/Pipeline-Deck/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 15 | GitHub Pages | [wenchiehlee/skills](https://github.com/wenchiehlee/skills) | 🐇 敏捷白兔 (`共享技能登錄庫`) | [https://wenchiehlee.github.io/skills/](https://wenchiehlee.github.io/skills/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 16 | GitHub Pages | [wenchiehlee/wenchiehlee.github.io](https://github.com/wenchiehlee/wenchiehlee.github.io) | 👤 個人旗艦 (`個人官方主站門戶`) | [https://wenchiehlee.github.io/](https://wenchiehlee.github.io/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 17 | GitHub Pages | [ZhongZheng782/Synology-Photo-Tagger](https://github.com/ZhongZheng782/Synology-Photo-Tagger) | 🐿️ 採集松鼠 (`AI 相片智慧標籤`) | [https://zhongzheng782.github.io/Synology-Photo-Tagger/](https://zhongzheng782.github.io/Synology-Photo-Tagger/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |
| 18 | GitHub Pages | [ZhongZheng782/YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | 🐋 聲波座頭鯨 (`影音 Podcast 萃取`) | [https://zhongzheng782.github.io/YoutubeAudio.Fetch/](https://zhongzheng782.github.io/YoutubeAudio.Fetch/) | 🟢 正常 (built) | `workflow` | 🌍 公開 |

| 19 | Synology Web Station | [ZhongZheng782/Mail-Deck](https://github.com/ZhongZheng782/Mail-Deck) | 🗄️ Synology 門戶 (`NAS Web Station`) | `/web/mail-deck/` | 🟢 正常發布 | `portal-pages-deploy.yml` | 🌍 公開 |
| 20 | Synology Web Station | [ZhongZheng782/Photo-Deck](https://github.com/ZhongZheng782/Photo-Deck) | 🗄️ Synology 門戶 (`NAS Web Station`) | `/web/photo-deck/` | 🟢 正常發布 | `portal-pages-deploy.yml` | 🌍 公開 |
| 21 | Synology Web Station | [ZhongZheng782/wenchiehlee.quickconnect.to](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to) | 🗄️ Synology 門戶 (`NAS Web Station`) | `/web/` | 🟢 正常發布 | `portal-pages-deploy.yml` | 🌍 公開 |


---

### 🛡️ 全域資安防護、Dependabot 與代碼品質觀測 (Security Posture & Code Quality)

- **秘密掃描防護 (Secret Scanning)**：`75 / 75` Public 庫啟用（總計 `75` 庫；另 `46` 個 Private 庫需 GHAS 付費授權）
- **阻擋推送防護 (Push Protection)**：`75` 個儲存庫啟用
- **Dependabot 自動安全修正**：`112` 個儲存庫啟用（Public `74 / 75` · Private `38 / 46`）
- **Private 庫自建掃描 (SecureRepoGuard · gitleaks + trivy)**：`43 / 43` Private 庫已覆蓋（秘密外洩 `1` 處 · Trivy 高/危漏洞 `3` Crit / `4` High · 設定風險 `18` 處）
- **Dependabot 待修復警報**：`21` 處（🔴 0 嚴重 · 🟠 8 高度 · 🟡 11 中度 · 🔵 2 低度）
- **CodeQL 代碼品質與安全漏洞**：`4` 處（🔴 0 嚴重 · 🟠 4 高度 · 🟡 0 中度 · 🔵 0 低度）
- **惡意代碼與外洩警報 (Malware / Leaks)**：`0` 處

#### ⚠️ 待處置資安警報與代碼品質儲存庫清單

| # | 組織 / 儲存庫 | Dependabot 警報 | CodeQL 漏洞 | 惡意代碼 | 嚴重等級分佈 (Crit/High/Med/Low) | 安全儀表板直達 |
|---|---|:---:|:---:|:---:|---|:---:|
| 1 | [ZhongZheng782/TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | **10** | 0 | 0 | `🔴 0 · 🟠 4 · 🟡 6 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/TravelAPP/security) |
| 2 | [ZhongZheng782/Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | **5** | 0 | 0 | `🔴 0 · 🟠 2 · 🟡 1 · 🔵 2` | [Security ↗](https://github.com/ZhongZheng782/Llm-Cli-APIServer/security) |
| 3 | [wenchiehlee/Pipeline-Deck](https://github.com/wenchiehlee/Pipeline-Deck) | 0 | **4** | 0 | `🔴 0 · 🟠 4 · 🟡 0 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee/Pipeline-Deck/security) |
| 4 | [wenchiehlee-money/biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | **1** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 1 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-money/biztrends.TW/security) |
| 5 | [wenchiehlee-money/TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | **1** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 1 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-money/TW-institutional-investment-theses/security) |
| 6 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | **1** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 1 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-money/TW-institutional-research/security) |
| 7 | [wenchiehlee/skills](https://github.com/wenchiehlee/skills) | **1** | 0 | 0 | `🔴 0 · 🟠 1 · 🟡 0 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee/skills/security) |
| 8 | [ZhongZheng782/Mac-mini](https://github.com/ZhongZheng782/Mac-mini) | **1** | 0 | 0 | `🔴 0 · 🟠 1 · 🟡 0 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/Mac-mini/security) |
| 9 | [ZhongZheng782/YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | **1** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 1 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/YoutubeAudio.Fetch/security) |

#### 🔒 Private 庫資安審查（SecureRepoGuard · Gitleaks + Trivy · 43/43 庫已掃描）

| # | Private 儲存庫 | Gitleaks / 秘密 | Trivy 漏洞 (C/H/M/L) | Trivy 設定 (C/H) | 詳細報告 |
|---|---|:---:|:---:|:---:|:---:|
| 1 | [ZhongZheng782/Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | 🔑 **1** | `0/2/1/2` | `0/3` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/Llm-Cli-APIServer) |
| 2 | [wenchiehlee-money/biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | 0 | `1/0/1/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=wenchiehlee-money/biztrends.TW) |
| 3 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | 0 | `1/0/1/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=wenchiehlee-money/TW-institutional-research) |
| 4 | [wenchiehlee-money/TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | 0 | `1/0/1/0` | `0/0` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=wenchiehlee-money/TW-institutional-investment-theses) |
| 5 | [ZhongZheng782/TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | 0 | `0/2/5/0` | `0/0` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/TravelAPP) |
| 6 | [ZhongZheng782/HomeAssistant](https://github.com/ZhongZheng782/HomeAssistant) | 0 | `0/0/0/0` | `0/3` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/HomeAssistant) |
| 7 | [ZhongZheng782/FamilyHealthyCheck](https://github.com/ZhongZheng782/FamilyHealthyCheck) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/FamilyHealthyCheck) |
| 8 | [ZhongZheng782/GoogleAnalytics](https://github.com/ZhongZheng782/GoogleAnalytics) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/GoogleAnalytics) |
| 9 | [ZhongZheng782/invoices](https://github.com/ZhongZheng782/invoices) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/invoices) |
| 10 | [ZhongZheng782/LineMonitoring](https://github.com/ZhongZheng782/LineMonitoring) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/LineMonitoring) |
| 11 | [ZhongZheng782/LinePriceBot](https://github.com/ZhongZheng782/LinePriceBot) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/LinePriceBot) |
| 12 | [ZhongZheng782/Mac-mini](https://github.com/ZhongZheng782/Mac-mini) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/Mac-mini) |
| 13 | [ZhongZheng782/Mail-Deck](https://github.com/ZhongZheng782/Mail-Deck) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/Mail-Deck) |
| 14 | [ZhongZheng782/NASearch](https://github.com/ZhongZheng782/NASearch) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/NASearch) |
| 15 | [ZhongZheng782/Secret-Deck](https://github.com/ZhongZheng782/Secret-Deck) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/Secret-Deck) |
| 16 | [ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager) | 0 | `0/0/0/0` | `0/1` | [🔐 私庫報告 ↗](https://wenchiehlee.github.io/Pipeline-Deck/private-report.html?repo=ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager) |

---

### 📁 `ZhongZheng782` (23 個 Repo · 共 115 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [NASearch](https://github.com/ZhongZheng782/NASearch) | **18** | - | ⚪ 預設 | 0 | `check-extracted.yml`, `check-index-paths.yml`, `check-pst-duplicates.yml`, `dsm-sdk-test.yml`, `eml-to-md.yml`, `fast-diagnostic.yml`, `fast-find.yml`, `fetch-summary.yml`, `find-pst.yml`, `full-find.yml`, `list-paths.yml`, `move-pst.yml`, `pst-convert.yml`, `run-and-print-scan.yml`, `scan-backup.yml`, `secretdeck-compare.yml`, `sync-report.yml`, `verify-converted.yml` |
| 2 | [Mac-mini](https://github.com/ZhongZheng782/Mac-mini) | **14** | - | ⚪ 預設 | ⚠️ **1** | `bench-params.yml`, `check-log.yml`, `check-python-arch.yml`, `deploy-mlx-api.yml`, `diagnose-ocr-network.yml`, `download-mlx-model.yml`, `eval-sample.yml`, `health-mlx-api.yml`, `rebuild-global-leaderboard.yml`, `run-pipeline.yml`, `secretdeck-compare.yml`, `setup-tailscale.yml`, `sync-gt-srt.yml`, `test-qwen3-thinking.yml` |
| 3 | [HomeAssistant](https://github.com/ZhongZheng782/HomeAssistant) | **13** | - | ⚪ 預設 | 0 | `accept-homeassistant-secretdeck-recovery.yml`, `check-ha-logs.yml`, `check-timetree.yml`, `configure-ha-hacs-xiaomi.yml`, `deploy-homeassistant-synology.yml`, `diagnose-lg-thinq.yml`, `diagnose-timetree-notify.yml`, `diagnose-washer-events.yml`, `homeassistant-secretdeck-compare.yml`, `update-uptimerobot-readme.yml`, `update-washer-readme.yml`, `update-xiaomi-miot-readme.yml`, `verify-secret-consistency.yml` |
| 4 | [andy](https://github.com/ZhongZheng782/andy) | **10** | - | ⚪ 預設 | 0 | `action-runner.yml`, `calibrate-esc.yml`, `car-test.yml`, `diagnose-reverse.yml`, `runner-monitor.yml`, `setup-donkeycar-env.yml`, `setup-nginx-proxy.yml`, `setup-tailscale-funnel.yml`, `shutdown.yml`, `start-driving.yml` |
| 5 | [wenchiehlee.quickconnect.to](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to) | **8** | - | ⚪ 預設 | 0 | `action-runner.yml`, `portal-pages-deploy.yml`, `reboot.yml`, `setup-nas-reverse-proxy.yml`, `setup-tailscale-funnel.yml`, `sync-ddns-table.yml`, `sync-nginx-conf.yml`, `update-uptimerobot-readme.yml` |
| 6 | [Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | **7** | - | ⚪ 預設 | ⚠️ **5** | `deploy-dashboard.yml`, `deploy-synology-nas.yml`, `docker-publish.yml`, `secretdeck-compare.yml`, `stop-nas.yml`, `update-stats.yml`, `upgrade-python-runtime.yml` |
| 7 | [Synology-Photo-Tagger](https://github.com/ZhongZheng782/Synology-Photo-Tagger) | **6** | [🟢 built](https://zhongzheng782.github.io/Synology-Photo-Tagger/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `probe-synology-photos-api.yml`, `probe-tailnet-mlx.yml`, `publish-image.yml`, `scout-image.yml`, `secretdeck-compare.yml` |
| 8 | [YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | **6** | [🟢 built](https://zhongzheng782.github.io/YoutubeAudio.Fetch/) | 🛡️ 啟用 | ⚠️ **1** | `daily-channel-fetch.yml`, `deploy-pages.yml`, `secretdeck-compare.yml`, `sync-to-biztrends.yml`, `update-readme-index.yml`, `update-source-settings.yml` |
| 9 | [wenchiehlee.quickconnect.to-Container.Manager](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager) | **5** | - | ⚪ 預設 | 0 | `actions.yml`, `authorize-ssh-key.yml`, `deploy-on-change.yml`, `deploy.yml`, `secretdeck-compare.yml` |
| 10 | [Yahoo.Finance](https://github.com/ZhongZheng782/Yahoo.Finance) | **4** | - | 🛡️ 啟用 | 0 | `Actions-fetch-wayback.yaml`, `Actions-fetch.yaml`, `Actions-update-lists.yaml`, `sync-up-forecast.yml` |
| 11 | [LineMonitoring](https://github.com/ZhongZheng782/LineMonitoring) | **3** | - | ⚪ 預設 | 0 | `collect-line-bot-logs.yml`, `deploy-synology-nas.yml`, `mac-runner-smoke.yml` |
| 12 | [Mail-Deck](https://github.com/ZhongZheng782/Mail-Deck) | **3** | - | ⚪ 預設 | 0 | `gmail-creditcard-label-sync.yml`, `portal-pages-deploy.yml`, `secretdeck-compare.yml` |
| 13 | [repo-map](https://github.com/ZhongZheng782/repo-map) | **3** | - | ⚪ 預設 | 0 | `check-readme.yml`, `data-deck-nas.yml`, `deck-list-dispatch.yml` |
| 14 | [FamilyHealthyCheck](https://github.com/ZhongZheng782/FamilyHealthyCheck) | **2** | - | ⚪ 預設 | 0 | `daily-health-check.yml`, `dsm-sdk-test.yml` |
| 15 | [invoices](https://github.com/ZhongZheng782/invoices) | **2** | - | ⚪ 預設 | 0 | `portal-pages-deploy.yml`, `secretdeck-compare.yml` |
| 16 | [Photo-Deck](https://github.com/ZhongZheng782/Photo-Deck) | **2** | - | ⚪ 預設 | 0 | `inventory-scan.yml`, `portal-pages-deploy.yml` |
| 17 | [Python-Actions.GoodInfo.Analyzer](https://github.com/ZhongZheng782/Python-Actions.GoodInfo.Analyzer) | **2** | - | ⚪ 預設 | 0 | `hybrid-fetch-and-analyze.yml`, `sync.yaml` |
| 18 | [Win11](https://github.com/ZhongZheng782/Win11) | **2** | - | 🛡️ 啟用 | 0 | `action-runner.yml`, `powershell.yml` |
| 19 | [AI-Usage](https://github.com/ZhongZheng782/AI-Usage) | **1** | - | ⚪ 預設 | 0 | `update-usage.yml` |
| 20 | [GoogleAnalytics](https://github.com/ZhongZheng782/GoogleAnalytics) | **1** | - | ⚪ 預設 | 0 | `daily-ga-monitor.yml` |
| 21 | [GoPublic](https://github.com/ZhongZheng782/GoPublic) | **1** | - | 🛡️ 啟用 | 0 | `sync-up.yml` |
| 22 | [Secret-Deck](https://github.com/ZhongZheng782/Secret-Deck) | **1** | - | ⚪ 預設 | 0 | `secret-deck-portal-deploy.yml` |
| 23 | [TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | **1** | - | ⚪ 預設 | ⚠️ **10** | `deploy-synology-nas.yml` |
| - | *其餘 11 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee` (29 個 Repo · 共 69 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [GoogleSearch.Factset](https://github.com/wenchiehlee/GoogleSearch.Factset) | **7** | - | 🛡️ 啟用 | 0 | `Actions-process.yaml`, `Actions-quarantine-files.yaml`, `Actions-search.yaml`, `Actions-update-lists.yaml`, `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `sync-up-配置檔案.yml` |
| 2 | [mkdocs-investment](https://github.com/wenchiehlee/mkdocs-investment) | **4** | [🟢 built](https://wenchiehlee.github.io/mkdocs-investment/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `mkdocs-deploy-gh-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 3 | [mkdocs-life](https://github.com/wenchiehlee/mkdocs-life) | **4** | [🟢 built](https://wenchiehlee.github.io/mkdocs-life/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `mkdocs-deploy-gh-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 4 | [mcp-cli](https://github.com/wenchiehlee/mcp-cli) | **3** | - | 🛡️ 啟用 | 0 | `ci.yml`, `npm-publish.yml`, `release.yml` |
| 5 | [mkdocs](https://github.com/wenchiehlee/mkdocs) | **3** | [🟢 built](https://wenchiehlee.github.io/mkdocs/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 6 | [Python-Actions.FinMind](https://github.com/wenchiehlee/Python-Actions.FinMind) | **3** | - | 🛡️ 啟用 | 0 | `daily-finmind-status.yml`, `sync-to-biztrends.yml`, `sync-up-配置檔案.yml` |
| 7 | [Python-Actions.OpenAI](https://github.com/wenchiehlee/Python-Actions.OpenAI) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 8 | [Python-Actions.OpenAPI](https://github.com/wenchiehlee/Python-Actions.OpenAPI) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 9 | [Python-Actions.PER](https://github.com/wenchiehlee/Python-Actions.PER) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 10 | [rss2md](https://github.com/wenchiehlee/rss2md) | **3** | - | 🛡️ 啟用 | 0 | `rss2md.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 11 | [Selenium-Actions.Auction](https://github.com/wenchiehlee/Selenium-Actions.Auction) | **3** | - | 🛡️ 啟用 | 0 | `Selenium-Action.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 12 | [Selenium-Actions.IPO](https://github.com/wenchiehlee/Selenium-Actions.IPO) | **3** | - | 🛡️ 啟用 | 0 | `Selenium-Action.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 13 | [skills](https://github.com/wenchiehlee/skills) | **3** | [🟢 built](https://wenchiehlee.github.io/skills/) | 🛡️ 啟用 | ⚠️ **1** | `deploy-pages.yml`, `publish-scribd-pdf-fetch.yml`, `update-skills-index.yml` |
| 14 | [twstock](https://github.com/wenchiehlee/twstock) | **3** | - | 🛡️ 啟用 | 0 | `sync-up-名單清單.yml`, `sync-up-配置檔案.yml`, `twstock-Action.yaml` |
| 15 | [GoPublic](https://github.com/wenchiehlee/GoPublic) | **2** | - | 🛡️ 啟用 | 0 | `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 16 | [llm](https://github.com/wenchiehlee/llm) | **2** | [🟢 built](https://wenchiehlee.github.io/llm/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `update-stats.yml` |
| 17 | [Pipeline-Deck](https://github.com/wenchiehlee/Pipeline-Deck) | **2** | [🟢 built](https://wenchiehlee.github.io/Pipeline-Deck/) | 🛡️ 啟用 | ⚠️ **4** | `deck-list.yml`, `deploy-pages.yml` |
| 18 | [wenchiehlee.github.io](https://github.com/wenchiehlee/wenchiehlee.github.io) | **2** | [🟢 built](https://wenchiehlee.github.io/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `jekyll.yml` |
| 19 | [whisper](https://github.com/wenchiehlee/whisper) | **2** | - | 🛡️ 啟用 | 0 | `python-publish.yml`, `test.yml` |
| 20 | [wjlee-barco](https://github.com/wenchiehlee/wjlee-barco) | **2** | - | 🛡️ 啟用 | 0 | `WP-post-workflow.yml`, `blog-post-workflow.yml` |
| 21 | [AI-Benchmark](https://github.com/wenchiehlee/AI-Benchmark) | **1** | - | 🛡️ 啟用 | 0 | `benchmark.yml` |
| 22 | [Analytics-Deck](https://github.com/wenchiehlee/Analytics-Deck) | **1** | [🟢 built](https://wenchiehlee.github.io/Analytics-Deck/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| 23 | [chromium](https://github.com/wenchiehlee/chromium) | **1** | - | 🛡️ 啟用 | 0 | `docker-publish.yml` |
| 24 | [dockers](https://github.com/wenchiehlee/dockers) | **1** | [🟢 built](https://wenchiehlee.github.io/dockers/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| 25 | [influxdb-action](https://github.com/wenchiehlee/influxdb-action) | **1** | - | 🛡️ 啟用 | 0 | `action.yml` |
| 26 | [Python-Actions.ChatGPTAutomation](https://github.com/wenchiehlee/Python-Actions.ChatGPTAutomation) | **1** | - | 🛡️ 啟用 | 0 | `Actions.yaml` |
| 27 | [Python.TWSE-History](https://github.com/wenchiehlee/Python.TWSE-History) | **1** | - | 🛡️ 啟用 | 0 | `TWSE-API-Action.yaml` |
| 28 | [SecureRepoGuard](https://github.com/wenchiehlee/SecureRepoGuard) | **1** | - | ⚪ 預設 | 0 | `daily-private-security-scan.yml` |
| 29 | [Selenium-Action.Goodinfo-Weekly](https://github.com/wenchiehlee/Selenium-Action.Goodinfo-Weekly) | **1** | - | ⚪ 預設 | 0 | `Selenium-Action_Template.yaml` |
| - | *其餘 4 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee-money` (15 個 Repo · 共 46 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | **7** | - | ⚪ 預設 | ⚠️ **1** | `check-data-health.yml`, `refresh-cycle-mapping-monthly.yml`, `sync_to_GoogleSheet.Banks.yml`, `sync_to_TAIEX_centralized.yml`, `sync_to_gopublic.yml`, `update_combined_dividends.yml`, `update_indices.yml` |
| 2 | [InvestorConference](https://github.com/wenchiehlee-money/InvestorConference) | **7** | [🟢 built](https://wenchiehlee-money.github.io/InvestorConference/) | 🛡️ 啟用 | 0 | `daily-ingest.yml`, `deploy-web.yml`, `ingest.yml`, `sync-gt-to-mac-mini.yml`, `sync-to-downstream.yml`, `sync-yahoo-finance-consensus.yml`, `test-fin-issues.yml` |
| 3 | [GoogleAlertManager](https://github.com/wenchiehlee-money/GoogleAlertManager) | **5** | [🟢 built](https://wenchiehlee-money.github.io/GoogleAlertManager/) | 🛡️ 啟用 | 0 | `analyze.yml`, `fetch.yml`, `issue-feedback.yml`, `sync-to-downstream.yml`, `test.yml` |
| 4 | [TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | **5** | - | ⚪ 預設 | 0 | `daily-gap-scan.yml`, `generate-reports.yml`, `issue-closed.yml`, `tag-to-references.yml`, `update-readme.yml` |
| 5 | [Facebook.Fetch](https://github.com/wenchiehlee-money/Facebook.Fetch) | **4** | - | 🛡️ 啟用 | 0 | `add-group-handler.yml`, `daily_fetch.yml`, `sync-to-biztrends.yml`, `tag-link-injector.yml` |
| 6 | [diagram-design](https://github.com/wenchiehlee-money/diagram-design) | **3** | - | 🛡️ 啟用 | 0 | `auto-bump.yml`, `ci.yml`, `pages.yml` |
| 7 | [My-TW-Coverage](https://github.com/wenchiehlee-money/My-TW-Coverage) | **3** | [🟢 built](https://wenchiehlee-money.github.io/My-TW-Coverage/) | 🛡️ 啟用 | 0 | `daily_update.yml`, `pages.yml`, `sync_to_googlealertmanager.yml` |
| 8 | [TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | **3** | - | ⚪ 預設 | ⚠️ **1** | `daily-llm-triage.yml`, `daily-watchlists.yml`, `sync-to-googlealertmanager.yml` |
| 9 | [ChatGPT](https://github.com/wenchiehlee-money/ChatGPT) | **2** | - | ⚪ 預設 | 0 | `sync-to-biztrends.yml`, `update-content-manifest.yml` |
| 10 | [VIX](https://github.com/wenchiehlee-money/VIX) | **2** | [🟢 built](https://wenchiehlee-money.github.io/VIX/) | 🛡️ 啟用 | 0 | `sync.yml`, `update-vix-data.yml` |
| 11 | [AI-Benchmark](https://github.com/wenchiehlee-money/AI-Benchmark) | **1** | - | 🛡️ 啟用 | 0 | `benchmark.yml` |
| 12 | [skills](https://github.com/wenchiehlee-money/skills) | **1** | - | 🛡️ 啟用 | 0 | `update-skills-index.yml` |
| 13 | [TaiwanLifeInsurance](https://github.com/wenchiehlee-money/TaiwanLifeInsurance) | **1** | - | 🛡️ 啟用 | 0 | `sync-to-biztrends.yml` |
| 14 | [TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | **1** | - | ⚪ 預設 | ⚠️ **1** | `daily-llm-triage.yml` |
| 15 | [TW-Margin-Monitor](https://github.com/wenchiehlee-money/TW-Margin-Monitor) | **1** | - | ⚪ 預設 | 0 | `daily.yml` |
| - | *其餘 17 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee-investment` (13 個 Repo · 共 30 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [InvestorEvents](https://github.com/wenchiehlee-investment/InvestorEvents) | **5** | - | 🛡️ 啟用 | 0 | `monthly-event-catalogs.yml`, `sync-to-Downstream.yml`, `sync-to-biztrends.yml`, `weekly-dividends.yml`, `weekly-earnings.yml` |
| 2 | [ConceptStocks](https://github.com/wenchiehlee-investment/ConceptStocks) | **4** | - | 🛡️ 啟用 | 0 | `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `update_company_financials.yml`, `update_conceptstocks.yml` |
| 3 | [Gemini-CLI](https://github.com/wenchiehlee-investment/Gemini-CLI) | **3** | - | 🛡️ 啟用 | 0 | `check_quota.yml`, `manual_scripts.yml`, `stock_events.yml` |
| 4 | [ic.tpex.org.tw](https://github.com/wenchiehlee-investment/ic.tpex.org.tw) | **3** | - | 🛡️ 啟用 | 0 | `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `update-supply-chain.yml` |
| 5 | [MOPS](https://github.com/wenchiehlee-investment/MOPS) | **3** | - | 🛡️ 啟用 | 0 | `Download.yaml`, `EarlyFilerDownload.yaml`, `sync-to-Downstream.yml` |
| 6 | [Python-Actions.GoodInfo.CompanyInfo](https://github.com/wenchiehlee-investment/Python-Actions.GoodInfo.CompanyInfo) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-to-Analyzer.yml`, `sync-to-biztrends.yml` |
| 7 | [GoodInfo.Test](https://github.com/wenchiehlee-investment/GoodInfo.Test) | **2** | - | 🛡️ 啟用 | 0 | `hybrid-cdp-pipeline.yml`, `test-actions-cdp.yml` |
| 8 | [TaiwanHouse](https://github.com/wenchiehlee-investment/TaiwanHouse) | **2** | - | 🛡️ 啟用 | 0 | `monthly_update.yml`, `sync-to-biztrends.yml` |
| 9 | [MarketCostDistribution](https://github.com/wenchiehlee-investment/MarketCostDistribution) | **1** | - | 🛡️ 啟用 | 0 | `sync-outputs.yml` |
| 10 | [poorstock](https://github.com/wenchiehlee-investment/poorstock) | **1** | - | 🛡️ 啟用 | 0 | `Actions.yaml` |
| 11 | [TAIFEX](https://github.com/wenchiehlee-investment/TAIFEX) | **1** | - | 🛡️ 啟用 | 0 | `fetch-taifex.yml` |
| 12 | [TaiwanLoanInterest](https://github.com/wenchiehlee-investment/TaiwanLoanInterest) | **1** | - | 🛡️ 啟用 | 0 | `monthly-cbc-update.yaml` |
| 13 | [wenchiehlee-investment.github.io](https://github.com/wenchiehlee-investment/wenchiehlee-investment.github.io) | **1** | [🟢 built](https://wenchiehlee-investment.github.io/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| - | *其餘 3 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee-ux` (1 個 Repo · 共 1 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [UX-Deck](https://github.com/wenchiehlee-ux/UX-Deck) | **1** | [🟢 built](https://wenchiehlee-ux.github.io/UX-Deck/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |

### 📁 `wenchiehlee-alert` (0 個 Repo · 共 0 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| - | *(目前尚無儲存庫)* | 0 | - | - | - | - |

### 📁 `wenchiehlee-life` (0 個 Repo · 共 0 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| - | *其餘 2 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `WJLEE1020` (1 個 Repo · 共 6 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [GoogleSheet.Banks](https://github.com/WJLEE1020/GoogleSheet.Banks) | **6** | - | ⚪ 預設 | 0 | `fugle_stock.yml`, `park_kpi_weekly.yml`, `premarket_report.yml`, `secretdeck-compare.yml`, `taiex_crash_top50.yml`, `update_historical.yml` |
| - | *其餘 2 個 Repo* | 0 | - | - | - | *(無 Actions)* |

<!-- PIPELINE_SUMMARY_END -->
