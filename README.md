# Pipeline-Deck

跨生態系 GitHub Actions 排程、數據萃取管道、GitOps 同步任務與雲端自動化引擎觀測中樞。

- 🌐 **線上門戶 (Live Portal)**: [https://wenchiehlee.github.io/Pipeline-Deck/](https://wenchiehlee.github.io/Pipeline-Deck/)

---

## Deck Family

- 🦌 **UX-Deck** ([Portal](https://wenchiehlee-ux.github.io/UX-Deck/) · [Repo](https://github.com/wenchiehlee-ux/UX-Deck)) — UX resources and presentation.
- 🐇 **Skill-Deck** ([Portal](https://wenchiehlee.github.io/skills/) · [Repo](https://github.com/wenchiehlee/skills)) — skills and related resources.
- 📊 **Analytics-Deck** ([Portal](https://wenchiehlee.github.io/Analytics-Deck/) · [Repo](https://github.com/wenchiehlee/Analytics-Deck)) — telemetry and analytics observability hub across ecosystem endpoints.
- ⚙️ **Pipeline-Deck** ([Portal](https://wenchiehlee.github.io/Pipeline-Deck/) · [Repo](https://github.com/wenchiehlee/Pipeline-Deck)) — pipeline workflows and automation resources.
- 📈 **Data-Deck** ([Portal](https://wenchiehlee-money.github.io/biztrends.TW/) · [Repo](https://github.com/wenchiehlee-money/biztrends.TW)) — Taiwan industry cycles, market trends, and data resources.
- 🧠 **Llm-Deck** ([Portal](https://wenchiehlee.github.io/llm/) · [Repo](https://github.com/wenchiehlee/llm)) — unified LLM client library, multi-provider fallback & smart routing.
- 🐳 **Docker-Deck** ([Portal](https://wenchiehlee.github.io/dockers/) · [Repo](https://github.com/wenchiehlee/dockers)) — Docker image discovery and usage.

---

<!-- PIPELINE_SUMMARY_START -->
## 🌐 全域工作流程、發布門戶與資安遙測統計 (Ecosystem Telemetry)

> **全域統計**：涵蓋 **7 大核心組織**，共有 **116 個活躍儲存庫**（排除已封存庫），其中 **84 個儲存庫** 具備自動化工作流，累計運行 **254 個工作流程 YAML 檔案**、**21 個發布門戶（GitHub Pages 18 + Synology 3）**，以及 **79 個啟用全方位資安防護庫**。（自動掃描更新於：`2026-12-03 15:28:46 UTC`）
>
> 🎯 **北極星核心維運指標 (North Star Quartet)**：**`254 / 84 / 5 / 2`**（**254** 個工作流程 YAML · **84** 個活躍 Actions 庫 · **5** 個嚴重警報 · **2** 個異常警告）

### 📊 組織工作流程、Pages 與資安分佈總覽

| 組織 / 帳號 (`Owner`) | 活躍儲存庫數 | 具備 Actions 的 Repo | 工作流程 YAML 數 | Pages 發布站點 | 資安防護啟用庫 | 待處置警報總數 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| [`ZhongZheng782`](https://github.com/ZhongZheng782) | 32 | 20 | **95** | 2 | 5 | **56** |
| [`wenchiehlee`](https://github.com/wenchiehlee) | 34 | 33 | **80** | 9 | 32 | **233** |
| [`wenchiehlee-money`](https://github.com/wenchiehlee-money) | 30 | 15 | **46** | 4 | 24 | **222** |
| [`wenchiehlee-investment`](https://github.com/wenchiehlee-investment) | 18 | 15 | **32** | 1 | 16 | **2** |
| [`wenchiehlee-ux`](https://github.com/wenchiehlee-ux) | 1 | 1 | **1** | 1 | 1 | 0 |
| [`wenchiehlee-alert`](https://github.com/wenchiehlee-alert) | 0 | 0 | **0** | 0 | 0 | 0 |
| [`wenchiehlee-life`](https://github.com/wenchiehlee-life) | 1 | 0 | **0** | 1 | 1 | 0 |
| **全域總計** | **116** | **84** | **254 個 YAML** | **21 門戶（Pages 18 + Synology 3）** | **79 庫** | **513 處** |

---

### 🚨 常態排程健康度與連續失敗監測 (Scheduled Consecutive Failures)

- **常態排程監測總數**：`74` 個工作流程
- **🚨 嚴重警報（連續失敗 ≥ 4 次）**：`5` 個
- **⚠️ 異常警告（連續失敗 1~3 次）**：`2` 個
- **🟢 正常運行（最新一次執行成功）**：`67` 個
- **恢復判定**：排程 workflow 的排程、push 或手動執行中，較新的成功會清除先前連續失敗。

#### 🔴 嚴重警報：常態排程連續失敗 ≥ 4 次清單

| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |
|---|---|---|---|:---:|:---:|---|:---:|
| 1 | [wenchiehlee-investment/Python-Actions.ModelsPriceAnalysis](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPriceAnalysis) | Taiwan Stock Market Price Ratio Analysis (v1.0.20) | `Actions.yaml` | **74 次** | `❌❌❌❌` | `2026-12-03T08:45:59` | [Run ↗](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPriceAnalysis/actions/runs/47069507745) |
| 2 | [wenchiehlee-money/TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | Update README Status | `update-readme.yml` | **70 次** | `❌❌❌❌` | `2026-12-03T10:21:45` | [Run ↗](https://github.com/wenchiehlee-money/TAIEX.TW/actions/runs/47085274502) |
| 3 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | Daily Watchlists | `daily-watchlists.yml` | **47 次** | `❌❌❌❌` | `2026-12-02T16:54:40` | [Run ↗](https://github.com/wenchiehlee-money/TW-institutional-research/actions/runs/46929758198) |
| 4 | [wenchiehlee-money/TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | Daily Data Gap Scan | `daily-gap-scan.yml` | **22 次** | `❌❌❌❌` | `2026-12-03T00:04:54` | [Run ↗](https://github.com/wenchiehlee-money/TAIEX.TW/actions/runs/47000253497) |
| 5 | [wenchiehlee-investment/Python-Actions.ModelsPricePredict-Claude](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPricePredict-Claude) | Model Training for GitHub Actions | `Actions.yaml` | **19 次** | `❌❌❌❌` | `2026-12-03T08:52:11` | [Run ↗](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPricePredict-Claude/actions/runs/47070473144) |

#### 🟡 異常警告：常態排程最新一次失敗（連續失敗 1~3 次）

| # | 儲存庫 | 工作流程名稱 | YAML 檔案 | 連續失敗次數 | 最近 4 次結果（含 push/手動） | 最新失敗時間 | 執行日誌 |
|---|---|---|---|:---:|:---:|---|:---:|
| 1 | [ZhongZheng782/Python-Actions.GoodInfo.Analyzer](https://github.com/ZhongZheng782/Python-Actions.GoodInfo.Analyzer) | Hybrid Scrape & Stage1 Extraction (main) | `hybrid-fetch-and-analyze.yml` | **1 次** | `❌✅✅✅` | `2026-12-03T04:34:33` | [Run ↗](https://github.com/ZhongZheng782/Python-Actions.GoodInfo.Analyzer/actions/runs/47036266580) |
| 2 | [wenchiehlee/Python-Actions.FinMind](https://github.com/wenchiehlee/Python-Actions.FinMind) | Daily FinMind status | `daily-finmind-status.yml` | **1 次** | `❌✅✅✅` | `2026-12-03T07:41:32` | [Run ↗](https://github.com/wenchiehlee/Python-Actions.FinMind/actions/runs/47060015152) |

#### ⚙️ Runner 環境告警（Node.js 棄用 / Runner 映像 / Action 設定）

- **Runner 環境告警**：`3` 筆，影響 `3` 個儲存庫 / `3` 個排程工作流程

| # | 告警等級 | 訊息內容 | 出現次數 | 受影響儲存庫數 |
|---|:---:|---|:---:|:---:|
| 1 | ⚠️ warning | Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: astral-sh/setup-uv@v5. For more information see: https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/ | 2 | 2 |
| 2 | ⚠️ warning | Node.js 20 is deprecated. The following actions target Node.js 20 but are being forced to run on Node.js 24: actions/checkout@v4, actions/setup-python@v5, BetaHuhn/repo-file-sync-action@v1. For more information see: https://github.blog/changelog/2025-09-19-deprecation-of-node-20-on-github-actions-runners/ | 1 | 1 |

#### 📋 腳本執行告警與失敗（工作流程執行期 Job Annotations）

- **腳本執行告警／失敗**：`23` 筆，影響 `12` 個儲存庫 / `14` 個排程工作流程

| # | 告警等級 | 訊息內容 | 出現次數 | 受影響儲存庫數 |
|---|:---:|---|:---:|:---:|
| 1 | 🔴 failure | Process completed with exit code 1. | 6 | 5 |
| 2 | 🔴 failure | Process completed with exit code 2. | 3 | 1 |
| 3 | 🔴 failure | The version '3.9' with architecture 'x64' was not found for Ubuntu 26.04.
The list of all available versions can be found here: https://raw.githubusercontent.com/actions/python-versions/main/versions-manifest.json | 2 | 2 |
| 4 | 🔴 failure | 464 valuation chart rows are broken or stale | 1 | 1 |
| 5 | ⚠️ warning | CSV timestamp health warning: stale=2, broken=0 | 1 | 1 |
| 6 | 🔴 failure | Command failed: git push https://***@github.com/wenchiehlee-money/biztrends.TW.git --force
To https://github.com/wenchiehlee-money/biztrends.TW.git
 ! [remote rejected] main -> main (cannot lock ref 'refs/heads/main': is at 7e9107fd61eaeadc369632b1fb88c7b741766cfd but expected b890ff792f9b3b7f0cb1bf0371ecce45b8a5268d)
error: failed to push some refs to 'https://github.com/wenchiehlee-money/biztrends.TW.git'
 | 1 | 1 |
| 7 | 🔴 failure | Command failed: git push https://***@github.com/wenchiehlee-money/biztrends.TW.git --force
To https://github.com/wenchiehlee-money/biztrends.TW.git
 ! [remote rejected] main -> main (cannot lock ref 'refs/heads/main': is at aabb1f33b78dc643297ea0fe3650014c724db2fe but expected 227e5f05d2a9e8931d38657f68cb596c251acaaf)
error: failed to push some refs to 'https://github.com/wenchiehlee-money/biztrends.TW.git'
 | 1 | 1 |
| 8 | ⚠️ warning | Could not connect to the runner's Chromium over CDP at http://10.222.0.10:9222: BrowserType.launch: Executable doesn't exist at /root/.cache/ms-playwright/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell | 1 | 1 |
| 9 | 🔴 failure | Not Found - https://docs.github.com/rest/repos/repos#get-a-repository | 1 | 1 |
| 10 | 🔴 failure | [CDP] 無法連線至任何 CDP 端點: ['http://10.222.0.10:9222', 'http://CHROMIUM:9222', 'http://chromium:9222', 'http://100.110.72.104:9222', 'http://192.168.31.101:9222', 'http://172.21.0.1:9222', 'http://127.0.0.1:9222'] | 1 | 1 |
| 11 | ⚠️ warning | fetch timed out after 240s for jimainotebook; skipping for this run | 1 | 1 |
| 12 | ⚠️ warning | fetch timed out after 240s for themarketmemo-playlist:UCg9lyHcJi4igB83EU5mwbSw; skipping for this run | 1 | 1 |
| 13 | ⚠️ warning | fetch timed out after 240s for wealth1974; skipping for this run | 1 | 1 |
| 14 | ℹ️ notice | hit MAX_KEYFRAME_VIDEOS_PER_RUN=15, leaving the rest of the backlog for the next run | 1 | 1 |
| 15 | ⚠️ warning | keyframe extraction failed for fubonsec_4Nf_LrVXyFg after retries, will retry on next run | 1 | 1 |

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

- **秘密掃描防護 (Secret Scanning)**：`79 / 79` Public 庫啟用（總計 `79` 庫；另 `37` 個 Private 庫需 GHAS 付費授權）
- **阻擋推送防護 (Push Protection)**：`79` 個儲存庫啟用
- **Dependabot 自動安全修正**：`116` 個儲存庫啟用（Public `79 / 79` · Private `37 / 37`）
- **Private 庫自建掃描 (SecureRepoGuard · gitleaks + trivy)**：`37 / 37` Private 庫已覆蓋（秘密外洩 `6` 處 · Trivy 高/危漏洞 `16` Crit / `72` High · 設定風險 `6` 處）
- **Dependabot 待修復警報**：`513` 處（🔴 46 嚴重 · 🟠 264 高度 · 🟡 181 中度 · 🔵 22 低度）
- **CodeQL 代碼品質與安全漏洞**：`0` 處（🔴 0 嚴重 · 🟠 0 高度 · 🟡 0 中度 · 🔵 0 低度）
- **惡意代碼與外洩警報 (Malware / Leaks)**：`0` 處

#### ⚠️ 待處置資安警報與代碼品質儲存庫清單

| # | 組織 / 儲存庫 | Dependabot 警報 | CodeQL 漏洞 | 惡意代碼 | 嚴重等級分佈 (Crit/High/Med/Low) | 安全儀表板直達 |
|---|---|:---:|:---:|:---:|---|:---:|
| 1 | [wenchiehlee-money/local-workspace-mcp](https://github.com/wenchiehlee-money/local-workspace-mcp) | **100** | 0 | 0 | `🔴 7 · 🟠 43 · 🟡 45 · 🔵 5` | [Security ↗](https://github.com/wenchiehlee-money/local-workspace-mcp/security) |
| 2 | [wenchiehlee/gsheet.action](https://github.com/wenchiehlee/gsheet.action) | **100** | 0 | 0 | `🔴 6 · 🟠 50 · 🟡 34 · 🔵 10` | [Security ↗](https://github.com/wenchiehlee/gsheet.action/security) |
| 3 | [wenchiehlee/repo-file-sync-action](https://github.com/wenchiehlee/repo-file-sync-action) | **79** | 0 | 0 | `🔴 9 · 🟠 40 · 🟡 26 · 🔵 4` | [Security ↗](https://github.com/wenchiehlee/repo-file-sync-action/security) |
| 4 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | **70** | 0 | 0 | `🔴 7 · 🟠 40 · 🟡 22 · 🔵 1` | [Security ↗](https://github.com/wenchiehlee-money/TW-institutional-research/security) |
| 5 | [wenchiehlee-money/TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | **52** | 0 | 0 | `🔴 7 · 🟠 30 · 🟡 15 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-money/TW-institutional-investment-theses/security) |
| 6 | [wenchiehlee/actions-readme-feed](https://github.com/wenchiehlee/actions-readme-feed) | **50** | 0 | 0 | `🔴 1 · 🟠 31 · 🟡 16 · 🔵 2` | [Security ↗](https://github.com/wenchiehlee/actions-readme-feed/security) |
| 7 | [ZhongZheng782/YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | **48** | 0 | 0 | `🔴 6 · 🟠 28 · 🟡 14 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/YoutubeAudio.Fetch/security) |
| 8 | [wenchiehlee/shell_gpt](https://github.com/wenchiehlee/shell_gpt) | **4** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 4 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee/shell_gpt/security) |
| 9 | [ZhongZheng782/Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | **4** | 0 | 0 | `🔴 1 · 🟠 1 · 🟡 2 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/Llm-Cli-APIServer/security) |
| 10 | [ZhongZheng782/TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | **3** | 0 | 0 | `🔴 0 · 🟠 1 · 🟡 2 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/TravelAPP/security) |
| 11 | [wenchiehlee-investment/ConceptStocks](https://github.com/wenchiehlee-investment/ConceptStocks) | **1** | 0 | 0 | `🔴 1 · 🟠 0 · 🟡 0 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-investment/ConceptStocks/security) |
| 12 | [wenchiehlee-investment/Python-Actions.GoodInfo.CompanyInfo](https://github.com/wenchiehlee-investment/Python-Actions.GoodInfo.CompanyInfo) | **1** | 0 | 0 | `🔴 1 · 🟠 0 · 🟡 0 · 🔵 0` | [Security ↗](https://github.com/wenchiehlee-investment/Python-Actions.GoodInfo.CompanyInfo/security) |
| 13 | [ZhongZheng782/Synology-Photo-Tagger](https://github.com/ZhongZheng782/Synology-Photo-Tagger) | **1** | 0 | 0 | `🔴 0 · 🟠 0 · 🟡 1 · 🔵 0` | [Security ↗](https://github.com/ZhongZheng782/Synology-Photo-Tagger/security) |

#### 🔒 Private 庫資安審查（SecureRepoGuard · Gitleaks + Trivy · 37/37 庫已掃描）

| # | Private 儲存庫 | Gitleaks / 秘密 | Trivy 漏洞 (C/H/M/L) | Trivy 設定 (C/H) | 詳細報告 |
|---|---|:---:|:---:|:---:|:---:|
| 1 | [ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager) | 🔑 **4** | `0/0/0/0` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 2 | [ZhongZheng782/wenchiehlee.quickconnect.to](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to) | 🔑 **2** | `0/0/0/0` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 3 | [wenchiehlee-money/TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | 0 | `7/40/22/1` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 4 | [wenchiehlee-money/TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | 0 | `7/30/15/0` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 5 | [ZhongZheng782/Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | 0 | `1/1/3/0` | `0/2` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 6 | [wenchiehlee-money/biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | 0 | `1/0/0/0` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 7 | [ZhongZheng782/TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | 0 | `0/1/3/0` | `0/0` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 8 | [ZhongZheng782/HomeAssistant](https://github.com/ZhongZheng782/HomeAssistant) | 0 | `0/0/0/0` | `0/2` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 9 | [ZhongZheng782/LineMonitoring](https://github.com/ZhongZheng782/LineMonitoring) | 0 | `0/0/0/0` | `0/1` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |
| 10 | [ZhongZheng782/LinePriceBot](https://github.com/ZhongZheng782/LinePriceBot) | 0 | `0/0/0/0` | `0/1` | [私庫報告 ↗](https://github.com/wenchiehlee/SecureRepoGuard/blob/master/reports/private_security_report.md) |

---

### 📁 `ZhongZheng782` (20 個 Repo · 共 95 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [NASearch](https://github.com/ZhongZheng782/NASearch) | **16** | - | ⚪ 預設 | 0 | `check-extracted.yml`, `check-index-paths.yml`, `check-pst-duplicates.yml`, `eml-to-md.yml`, `fast-diagnostic.yml`, `fast-find.yml`, `fetch-summary.yml`, `find-pst.yml`, `full-find.yml`, `list-paths.yml`, `move-pst.yml`, `pst-convert.yml`, `run-and-print-scan.yml`, `scan-backup.yml`, `sync-report.yml`, `verify-converted.yml` |
| 2 | [Mac-mini](https://github.com/ZhongZheng782/Mac-mini) | **13** | - | ⚪ 預設 | 0 | `bench-params.yml`, `check-log.yml`, `check-python-arch.yml`, `deploy-mlx-api.yml`, `diagnose-ocr-network.yml`, `download-mlx-model.yml`, `eval-sample.yml`, `health-mlx-api.yml`, `rebuild-global-leaderboard.yml`, `run-pipeline.yml`, `setup-tailscale.yml`, `sync-gt-srt.yml`, `test-qwen3-thinking.yml` |
| 3 | [andy](https://github.com/ZhongZheng782/andy) | **10** | - | ⚪ 預設 | 0 | `action-runner.yml`, `calibrate-esc.yml`, `car-test.yml`, `diagnose-reverse.yml`, `runner-monitor.yml`, `setup-donkeycar-env.yml`, `setup-nginx-proxy.yml`, `setup-tailscale-funnel.yml`, `shutdown.yml`, `start-driving.yml` |
| 4 | [HomeAssistant](https://github.com/ZhongZheng782/HomeAssistant) | **10** | - | ⚪ 預設 | 0 | `check-ha-logs.yml`, `check-timetree.yml`, `configure-ha-hacs-xiaomi.yml`, `deploy-homeassistant-synology.yml`, `diagnose-lg-thinq.yml`, `diagnose-timetree-notify.yml`, `diagnose-washer-events.yml`, `update-uptimerobot-readme.yml`, `update-washer-readme.yml`, `update-xiaomi-miot-readme.yml` |
| 5 | [wenchiehlee.quickconnect.to](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to) | **8** | - | ⚪ 預設 | 0 | `action-runner.yml`, `portal-pages-deploy.yml`, `reboot.yml`, `setup-nas-reverse-proxy.yml`, `setup-tailscale-funnel.yml`, `sync-ddns-table.yml`, `sync-nginx-conf.yml`, `update-uptimerobot-readme.yml` |
| 6 | [Llm-Cli-APIServer](https://github.com/ZhongZheng782/Llm-Cli-APIServer) | **5** | - | ⚪ 預設 | ⚠️ **4** | `deploy-synology-nas.yml`, `docker-publish.yml`, `stop-nas.yml`, `update-stats.yml`, `upgrade-python-runtime.yml` |
| 7 | [Synology-Photo-Tagger](https://github.com/ZhongZheng782/Synology-Photo-Tagger) | **5** | [🟢 built](https://zhongzheng782.github.io/Synology-Photo-Tagger/) | 🛡️ 啟用 | ⚠️ **1** | `deploy-pages.yml`, `probe-synology-photos-api.yml`, `probe-tailnet-mlx.yml`, `publish-image.yml`, `scout-image.yml` |
| 8 | [wenchiehlee.quickconnect.to-Container.Manager](https://github.com/ZhongZheng782/wenchiehlee.quickconnect.to-Container.Manager) | **5** | - | ⚪ 預設 | 0 | `actions.yml`, `authorize-ssh-key.yml`, `connect-cdp-net.yml`, `deploy-on-change.yml`, `deploy.yml` |
| 9 | [YoutubeAudio.Fetch](https://github.com/ZhongZheng782/YoutubeAudio.Fetch) | **5** | [🟢 built](https://zhongzheng782.github.io/YoutubeAudio.Fetch/) | 🛡️ 啟用 | ⚠️ **48** | `daily-channel-fetch.yml`, `deploy-pages.yml`, `sync-to-biztrends.yml`, `update-readme-index.yml`, `update-source-settings.yml` |
| 10 | [Yahoo.Finance](https://github.com/ZhongZheng782/Yahoo.Finance) | **4** | - | 🛡️ 啟用 | 0 | `Actions-fetch-wayback.yaml`, `Actions-fetch.yaml`, `Actions-update-lists.yaml`, `sync-up-forecast.yml` |
| 11 | [LineMonitoring](https://github.com/ZhongZheng782/LineMonitoring) | **3** | - | ⚪ 預設 | 0 | `collect-line-bot-logs.yml`, `deploy-synology-nas.yml`, `mac-runner-smoke.yml` |
| 12 | [Python-Actions.GoodInfo.Analyzer](https://github.com/ZhongZheng782/Python-Actions.GoodInfo.Analyzer) | **2** | - | ⚪ 預設 | 0 | `hybrid-fetch-and-analyze.yml`, `sync.yaml` |
| 13 | [Win11](https://github.com/ZhongZheng782/Win11) | **2** | - | 🛡️ 啟用 | 0 | `action-runner.yml`, `powershell.yml` |
| 14 | [AI-Usage](https://github.com/ZhongZheng782/AI-Usage) | **1** | - | ⚪ 預設 | 0 | `update-usage.yml` |
| 15 | [FamilyHealthyCheck](https://github.com/ZhongZheng782/FamilyHealthyCheck) | **1** | - | ⚪ 預設 | 0 | `daily-health-check.yml` |
| 16 | [GoogleAnalytics](https://github.com/ZhongZheng782/GoogleAnalytics) | **1** | - | ⚪ 預設 | 0 | `daily-ga-monitor.yml` |
| 17 | [GoPublic](https://github.com/ZhongZheng782/GoPublic) | **1** | - | 🛡️ 啟用 | 0 | `sync-up.yml` |
| 18 | [Mail-Deck](https://github.com/ZhongZheng782/Mail-Deck) | **1** | - | ⚪ 預設 | 0 | `portal-pages-deploy.yml` |
| 19 | [Photo-Deck](https://github.com/ZhongZheng782/Photo-Deck) | **1** | - | ⚪ 預設 | 0 | `portal-pages-deploy.yml` |
| 20 | [TravelAPP](https://github.com/ZhongZheng782/TravelAPP) | **1** | - | ⚪ 預設 | ⚠️ **3** | `deploy-synology-nas.yml` |
| - | *其餘 12 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee` (33 個 Repo · 共 80 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [GoogleSearch.Factset](https://github.com/wenchiehlee/GoogleSearch.Factset) | **7** | - | 🛡️ 啟用 | 0 | `Actions-process.yaml`, `Actions-quarantine-files.yaml`, `Actions-search.yaml`, `Actions-update-lists.yaml`, `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `sync-up-配置檔案.yml` |
| 2 | [repo-file-sync-action](https://github.com/wenchiehlee/repo-file-sync-action) | **5** | - | 🛡️ 啟用 | ⚠️ **79** | `dependabot.yml`, `latest-tag.yml`, `node.yml`, `release-scheduler.yml`, `release.yml` |
| 3 | [mkdocs-investment](https://github.com/wenchiehlee/mkdocs-investment) | **4** | [🟢 built](https://wenchiehlee.github.io/mkdocs-investment/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `mkdocs-deploy-gh-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 4 | [mkdocs-life](https://github.com/wenchiehlee/mkdocs-life) | **4** | [🟢 built](https://wenchiehlee.github.io/mkdocs-life/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `mkdocs-deploy-gh-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 5 | [actions-readme-feed](https://github.com/wenchiehlee/actions-readme-feed) | **3** | - | 🛡️ 啟用 | ⚠️ **50** | `release.yml`, `test-and-run.yml`, `update-devcontainer.yml` |
| 6 | [gsheet.action](https://github.com/wenchiehlee/gsheet.action) | **3** | - | 🛡️ 啟用 | ⚠️ **100** | `e2e.yml`, `semantic-release.yml`, `test-and-release.yml` |
| 7 | [mcp-cli](https://github.com/wenchiehlee/mcp-cli) | **3** | - | 🛡️ 啟用 | 0 | `ci.yml`, `npm-publish.yml`, `release.yml` |
| 8 | [mkdocs](https://github.com/wenchiehlee/mkdocs) | **3** | [🟢 built](https://wenchiehlee.github.io/mkdocs/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 9 | [Python-Actions.FinMind](https://github.com/wenchiehlee/Python-Actions.FinMind) | **3** | - | 🛡️ 啟用 | 0 | `daily-finmind-status.yml`, `sync-to-biztrends.yml`, `sync-up-配置檔案.yml` |
| 10 | [Python-Actions.OpenAI](https://github.com/wenchiehlee/Python-Actions.OpenAI) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 11 | [Python-Actions.OpenAPI](https://github.com/wenchiehlee/Python-Actions.OpenAPI) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 12 | [Python-Actions.PER](https://github.com/wenchiehlee/Python-Actions.PER) | **3** | - | 🛡️ 啟用 | 0 | `Actions.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 13 | [rss2md](https://github.com/wenchiehlee/rss2md) | **3** | - | 🛡️ 啟用 | 0 | `rss2md.yml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 14 | [Selenium-Actions.Auction](https://github.com/wenchiehlee/Selenium-Actions.Auction) | **3** | - | 🛡️ 啟用 | 0 | `Selenium-Action.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 15 | [Selenium-Actions.IPO](https://github.com/wenchiehlee/Selenium-Actions.IPO) | **3** | - | 🛡️ 啟用 | 0 | `Selenium-Action.yaml`, `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 16 | [skills](https://github.com/wenchiehlee/skills) | **3** | [🟢 built](https://wenchiehlee.github.io/skills/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `publish-scribd-pdf-fetch.yml`, `update-skills-index.yml` |
| 17 | [twstock](https://github.com/wenchiehlee/twstock) | **3** | - | 🛡️ 啟用 | 0 | `sync-up-名單清單.yml`, `sync-up-配置檔案.yml`, `twstock-Action.yaml` |
| 18 | [GoPublic](https://github.com/wenchiehlee/GoPublic) | **2** | - | 🛡️ 啟用 | 0 | `sync-up-名單清單.yml`, `sync-up-配置檔案.yml` |
| 19 | [llm](https://github.com/wenchiehlee/llm) | **2** | [🟢 built](https://wenchiehlee.github.io/llm/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `update-stats.yml` |
| 20 | [wenchiehlee.github.io](https://github.com/wenchiehlee/wenchiehlee.github.io) | **2** | [🟢 built](https://wenchiehlee.github.io/) | 🛡️ 啟用 | 0 | `deploy-pages.yml`, `jekyll.yml` |
| 21 | [whisper](https://github.com/wenchiehlee/whisper) | **2** | - | 🛡️ 啟用 | 0 | `python-publish.yml`, `test.yml` |
| 22 | [wjlee-barco](https://github.com/wenchiehlee/wjlee-barco) | **2** | - | 🛡️ 啟用 | 0 | `WP-post-workflow.yml`, `blog-post-workflow.yml` |
| 23 | [AI-Benchmark](https://github.com/wenchiehlee/AI-Benchmark) | **1** | - | 🛡️ 啟用 | 0 | `benchmark.yml` |
| 24 | [Analytics-Deck](https://github.com/wenchiehlee/Analytics-Deck) | **1** | [🟢 built](https://wenchiehlee.github.io/Analytics-Deck/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| 25 | [chromium](https://github.com/wenchiehlee/chromium) | **1** | - | 🛡️ 啟用 | 0 | `docker-publish.yml` |
| 26 | [dockers](https://github.com/wenchiehlee/dockers) | **1** | [🟢 built](https://wenchiehlee.github.io/dockers/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| 27 | [influxdb-action](https://github.com/wenchiehlee/influxdb-action) | **1** | - | 🛡️ 啟用 | 0 | `action.yml` |
| 28 | [Pipeline-Deck](https://github.com/wenchiehlee/Pipeline-Deck) | **1** | [🟢 built](https://wenchiehlee.github.io/Pipeline-Deck/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
| 29 | [Python-Actions.ChatGPTAutomation](https://github.com/wenchiehlee/Python-Actions.ChatGPTAutomation) | **1** | - | 🛡️ 啟用 | 0 | `Actions.yaml` |
| 30 | [Python.TWSE-History](https://github.com/wenchiehlee/Python.TWSE-History) | **1** | - | 🛡️ 啟用 | 0 | `TWSE-API-Action.yaml` |
| 31 | [SecureRepoGuard](https://github.com/wenchiehlee/SecureRepoGuard) | **1** | - | ⚪ 預設 | 0 | `daily-private-security-scan.yml` |
| 32 | [Selenium-Action.Goodinfo-Weekly](https://github.com/wenchiehlee/Selenium-Action.Goodinfo-Weekly) | **1** | - | ⚪ 預設 | 0 | `Selenium-Action_Template.yaml` |
| 33 | [shell_gpt](https://github.com/wenchiehlee/shell_gpt) | **1** | - | 🛡️ 啟用 | ⚠️ **4** | `lint_test.yml` |
| - | *其餘 1 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee-money` (15 個 Repo · 共 46 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [biztrends.TW](https://github.com/wenchiehlee-money/biztrends.TW) | **7** | - | ⚪ 預設 | 0 | `check-data-health.yml`, `refresh-cycle-mapping-monthly.yml`, `sync_to_GoogleSheet.Banks.yml`, `sync_to_TAIEX_centralized.yml`, `sync_to_gopublic.yml`, `update_combined_dividends.yml`, `update_indices.yml` |
| 2 | [InvestorConference](https://github.com/wenchiehlee-money/InvestorConference) | **7** | [🟢 built](https://wenchiehlee-money.github.io/InvestorConference/) | 🛡️ 啟用 | 0 | `daily-ingest.yml`, `deploy-web.yml`, `ingest.yml`, `sync-gt-to-mac-mini.yml`, `sync-to-downstream.yml`, `sync-yahoo-finance-consensus.yml`, `test-fin-issues.yml` |
| 3 | [GoogleAlertManager](https://github.com/wenchiehlee-money/GoogleAlertManager) | **5** | [🟢 built](https://wenchiehlee-money.github.io/GoogleAlertManager/) | 🛡️ 啟用 | 0 | `analyze.yml`, `fetch.yml`, `issue-feedback.yml`, `sync-to-downstream.yml`, `test.yml` |
| 4 | [TAIEX.TW](https://github.com/wenchiehlee-money/TAIEX.TW) | **5** | - | ⚪ 預設 | 0 | `daily-gap-scan.yml`, `generate-reports.yml`, `issue-closed.yml`, `tag-to-references.yml`, `update-readme.yml` |
| 5 | [Facebook.Fetch](https://github.com/wenchiehlee-money/Facebook.Fetch) | **4** | - | 🛡️ 啟用 | 0 | `add-group-handler.yml`, `daily_fetch.yml`, `sync-to-biztrends.yml`, `tag-link-injector.yml` |
| 6 | [diagram-design](https://github.com/wenchiehlee-money/diagram-design) | **3** | - | 🛡️ 啟用 | 0 | `auto-bump.yml`, `ci.yml`, `pages.yml` |
| 7 | [My-TW-Coverage](https://github.com/wenchiehlee-money/My-TW-Coverage) | **3** | [🟢 built](https://wenchiehlee-money.github.io/My-TW-Coverage/) | 🛡️ 啟用 | 0 | `daily_update.yml`, `pages.yml`, `sync_to_googlealertmanager.yml` |
| 8 | [TW-institutional-research](https://github.com/wenchiehlee-money/TW-institutional-research) | **3** | - | ⚪ 預設 | ⚠️ **70** | `daily-llm-triage.yml`, `daily-watchlists.yml`, `sync-to-googlealertmanager.yml` |
| 9 | [ChatGPT](https://github.com/wenchiehlee-money/ChatGPT) | **2** | - | ⚪ 預設 | 0 | `sync-to-biztrends.yml`, `update-content-manifest.yml` |
| 10 | [VIX](https://github.com/wenchiehlee-money/VIX) | **2** | [🟢 built](https://wenchiehlee-money.github.io/VIX/) | 🛡️ 啟用 | 0 | `sync.yml`, `update-vix-data.yml` |
| 11 | [AI-Benchmark](https://github.com/wenchiehlee-money/AI-Benchmark) | **1** | - | 🛡️ 啟用 | 0 | `benchmark.yml` |
| 12 | [local-workspace-mcp](https://github.com/wenchiehlee-money/local-workspace-mcp) | **1** | - | 🛡️ 啟用 | ⚠️ **100** | `test.yml` |
| 13 | [skills](https://github.com/wenchiehlee-money/skills) | **1** | - | 🛡️ 啟用 | 0 | `update-skills-index.yml` |
| 14 | [TaiwanLifeInsurance](https://github.com/wenchiehlee-money/TaiwanLifeInsurance) | **1** | - | 🛡️ 啟用 | 0 | `sync-to-biztrends.yml` |
| 15 | [TW-institutional-investment-theses](https://github.com/wenchiehlee-money/TW-institutional-investment-theses) | **1** | - | ⚪ 預設 | ⚠️ **52** | `daily-llm-triage.yml` |
| - | *其餘 15 個 Repo* | 0 | - | - | - | *(無 Actions)* |

### 📁 `wenchiehlee-investment` (15 個 Repo · 共 32 個 YAML)

| # | 儲存庫名稱 | YAML 數 | Pages 狀態 | 資安防護 | 待處置警報 | 工作流程 YAML 清單 |
|---|---|:---:|:---:|:---:|:---:|---|
| 1 | [InvestorEvents](https://github.com/wenchiehlee-investment/InvestorEvents) | **5** | - | 🛡️ 啟用 | 0 | `monthly-event-catalogs.yml`, `sync-to-Downstream.yml`, `sync-to-biztrends.yml`, `weekly-dividends.yml`, `weekly-earnings.yml` |
| 2 | [ConceptStocks](https://github.com/wenchiehlee-investment/ConceptStocks) | **4** | - | 🛡️ 啟用 | ⚠️ **1** | `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `update_company_financials.yml`, `update_conceptstocks.yml` |
| 3 | [Gemini-CLI](https://github.com/wenchiehlee-investment/Gemini-CLI) | **3** | - | 🛡️ 啟用 | 0 | `check_quota.yml`, `manual_scripts.yml`, `stock_events.yml` |
| 4 | [ic.tpex.org.tw](https://github.com/wenchiehlee-investment/ic.tpex.org.tw) | **3** | - | 🛡️ 啟用 | 0 | `sync-to-Analyzer.yml`, `sync-to-biztrends.yml`, `update-supply-chain.yml` |
| 5 | [MOPS](https://github.com/wenchiehlee-investment/MOPS) | **3** | - | 🛡️ 啟用 | 0 | `Download.yaml`, `EarlyFilerDownload.yaml`, `sync-to-Downstream.yml` |
| 6 | [Python-Actions.GoodInfo.CompanyInfo](https://github.com/wenchiehlee-investment/Python-Actions.GoodInfo.CompanyInfo) | **3** | - | 🛡️ 啟用 | ⚠️ **1** | `Actions.yaml`, `sync-to-Analyzer.yml`, `sync-to-biztrends.yml` |
| 7 | [GoodInfo.Test](https://github.com/wenchiehlee-investment/GoodInfo.Test) | **2** | - | 🛡️ 啟用 | 0 | `hybrid-cdp-pipeline.yml`, `test-actions-cdp.yml` |
| 8 | [TaiwanHouse](https://github.com/wenchiehlee-investment/TaiwanHouse) | **2** | - | 🛡️ 啟用 | 0 | `monthly_update.yml`, `sync-to-biztrends.yml` |
| 9 | [MarketCostDistribution](https://github.com/wenchiehlee-investment/MarketCostDistribution) | **1** | - | 🛡️ 啟用 | 0 | `sync-outputs.yml` |
| 10 | [poorstock](https://github.com/wenchiehlee-investment/poorstock) | **1** | - | 🛡️ 啟用 | 0 | `Actions.yaml` |
| 11 | [Python-Actions.ModelsPriceAnalysis](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPriceAnalysis) | **1** | - | ⚪ 預設 | 0 | `Actions.yaml` |
| 12 | [Python-Actions.ModelsPricePredict-Claude](https://github.com/wenchiehlee-investment/Python-Actions.ModelsPricePredict-Claude) | **1** | - | ⚪ 預設 | 0 | `Actions.yaml` |
| 13 | [TAIFEX](https://github.com/wenchiehlee-investment/TAIFEX) | **1** | - | 🛡️ 啟用 | 0 | `fetch-taifex.yml` |
| 14 | [TaiwanLoanInterest](https://github.com/wenchiehlee-investment/TaiwanLoanInterest) | **1** | - | 🛡️ 啟用 | 0 | `monthly-cbc-update.yaml` |
| 15 | [wenchiehlee-investment.github.io](https://github.com/wenchiehlee-investment/wenchiehlee-investment.github.io) | **1** | [🟢 built](https://wenchiehlee-investment.github.io/) | 🛡️ 啟用 | 0 | `deploy-pages.yml` |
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
| - | *其餘 1 個 Repo* | 0 | - | - | - | *(無 Actions)* |

<!-- PIPELINE_SUMMARY_END -->
