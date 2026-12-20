# Document Readiness｜文件就緒度

[Portal](https://wenchiehlee.github.io/Pipeline-Deck/#documents) 沿用每日 08:00（台北）與手動、指定路徑推送的遙測流程。由既有 GitHub API 清冊掃描預設分支，包含無工作流程的 Repo。統計以本次可見的 owner/repo 去重，無權列出的 Repo 無法計入。沿用 Pipeline 未封存清冊，封存庫不進入掃描、統計、篩選、明細或歷史。

## 驗證口徑

- D01、D04 檢查根目錄 README.md 與 MASTER_INDEX.md。D02 第一個子標題須為「## 入口」。D03 驗證入口中的行內 Markdown 連結。D05 第一個連結須為 MASTER_INDEX.md 或 ./MASTER_INDEX.md。
- D06 比對中央地圖領域中的 GitHub owner/repo，名稱忽略大小寫。中央來源無法讀取或格式無法辨認時標示 Unknown。
- D07 檢查 MASTER_INDEX.md 的 GitHub 行內跨庫連結，無跨庫連結時不要求新增。僅核對清冊中的 repo 及可解析的 blob/tree 路徑。外部未知、錨點、無存取權等不宣告通過。每庫最多核對 30 個入口及 100 個跨庫連結。參照式連結、HTML 與動態內容不在目前解析範圍。
- D08 以最新提交與較早更新的文件之間的整天數估算落差，超過 90 天提醒複查。這是維護訊號，無法判定文件內容或業務資料是否過期。

兩份文件任一確認缺少為 Missing。文件存在但有未通過項目為 Partial。無法確認而無已知缺失為 Unknown。全部通過為 Ready。未封存且明確核准豁免為 Exempt。僅 Exempt 不計入就緒率分母，未封存不授予業務使用資格。scripts/document_exemptions.json 可登錄經核准的公開 owner/repo 與審核依據，禁止填入敏感資訊。

## 維護

data/pipeline_summary.json 的 documents 保留最近 30 個 UTC 掃描日的彙總，同日更新覆蓋。只保留 scope 為 non-archived 的紀錄，舊版合併封存與豁免的統計不混入趨勢。公開明細不寫入文件內容或原始檢查錯誤。私庫明細沿用 PRIVATE_REPORT_TOKEN 加密，無金鑰僅計入統計。由瀏覽器在 HTTPS 下解鎖，離開前可重新鎖定。

測試使用 python -m unittest discover -s tests -v。先檢查 Portal 入口、篩選與就緒原因，再修正各 Repo 文件或產生器，於下一次掃描確認改善。

## 掃描與可見範圍

總數包含本次工作流程可列舉的公庫與私庫。未解鎖時只搜尋公庫，解鎖後保留原搜尋條件並加入私庫。中央索引中未列入清冊的來源只顯示數量。
WJLEE1020 使用 GitHub Actions secret PAT_WJLEE1020，未設定時沿用 ECOSYSTEM_PAT 或工作流程預設權杖。權杖須獲目標組織授權，文件檢查需要讀取儲存庫內容。若組織列出 0 庫，先確認授權範圍。報表解鎖密碼不能擴大掃描權限。

## 監控範圍

預設只看 repo-map/MASTER_INDEX.md 直接連結且列入清冊的未封存庫。多領域共用的庫只計一次。選「全部 Pipeline」可查看完整清冊。中央索引無法讀取時自動顯示全部。兩個範圍分開統計，索引趨勢從首次記錄起算。私庫計入總數，解鎖後可查看明細。

## Deck Family

每日掃描依中央索引的 Deck Family 表將完整 owner/repo 納入領域對照。公開 README 與頁尾共用同一份 cards。只有 Portal 欄標為 Pages 且確認公開的庫會產生 Pages 與 Repo 連結。NAS · 授權項目只公開名稱與頁內解鎖入口。NAS 位址只放在加密報表，解鎖後由 NAS 導覽頁連到 GitHub 授權的研究報表。其他成員不列入公開導覽。

清單缺失或格式錯誤時，掃描發出警告，README 保留前次清單，頁尾停用導覽。修改表格時應執行文件測試並檢查產生頁面。
