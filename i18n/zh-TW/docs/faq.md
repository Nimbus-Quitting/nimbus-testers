# 常見問題

[English](../../../docs/faq.md) · [简体中文](../../zh-CN/docs/faq.md) · [日本語](../../ja/docs/faq.md) · [Español](../../es/docs/faq.md) · [Português](../../pt-BR/docs/faq.md) · [Tiếng Việt](../../vi/docs/faq.md) · [Türkçe](../../tr/docs/faq.md) · [Deutsch](../../de/docs/faq.md) · [हिन्दी](../../hi/docs/faq.md) · [한국어](../../ko/docs/faq.md) · [العربية](../../ar/docs/faq.md) · [Русский](../../ru/docs/faq.md) · [Bahasa Indonesia](../../id/docs/faq.md) · [Italiano](../../it/docs/faq.md) · [Svenska](../../sv/docs/faq.md) · [Polski](../../pl/docs/faq.md) · [Shqip](../../sq/docs/faq.md) · 繁體中文

## 20 位代理會不會只是把同一個 Bug 重複找 20 次？

不會。在 LocalSend 的測試中，103 份報告對應 46 個不重複的 Bug，其中 29 個僅由單一位代理發現，包含唯一的阻斷性問題（[圖表](examples.md#localsend-20-位代理20-支裝置14-種語言)）。由右至左排版的 Bug 只出現在兩位阿拉伯語角色上，平板專屬問題則由四台平板抓出。會重複回報的多半是每個人都會撞上的全域狀態，例如空白的裝置清單。

## 大約需要花多少錢？

公開儲存庫的 GitHub 執行器（包含 macOS）皆為免費。在[這些實測紀錄](../../../docs/runs/)中，每位代理的模型用量落在 $0.15 到 $0.55 之間，20 支手機合計約 $5。若使用 Claude 訂閱方案，執行會直接扣抵方案用量而不另計帳單。如果想進一步壓低成本，可以指定 `model=haiku` 或改接其他服務商的模型：[docs/cheaper-models.md](../../../docs/cheaper-models.md)。

## 跑一次需要多久？

每位代理的探索時間約 1 到 18 分鐘。AnkiDroid 的 10 位 Android 代理從啟動到最後一份報告不到 10 分鐘；LocalSend 的 20 支裝置（含建置）耗時 69 分鐘，主因是免費方案同一時間最多只能並跑 5 個 macOS 工作。

## 需要準備 Mac 嗎？

不需要。所有測試都跑在 GitHub 執行器上：Android 用 Linux，iOS 用 macOS。你只需要 `gh` CLI 以及 Claude 訂閱或 API 金鑰，剩下交給 `./setup.sh`（Windows 為 `.\setup.ps1`）即可完成。

## 跑兩次會得到一模一樣的結果嗎？

不會。因為每位代理都會自由探索，兩次執行絕不會走完全相同的路線：你可以期待抓到相同類型的 Bug，但不會是逐筆一模一樣的清單。回歸驗證請保留腳本化測試（Maestro、Appium），詳見[比較說明](../../../docs/compare.md)。

## 我的測試報告會公開嗎？

不會。公開儲存庫的工作流程日誌是公開的，因此報告、截圖與錄影在離開執行器前就會用你的公鑰加密，只有你能解密。手機內部也會封鎖分析追蹤網域。請一律使用測試帳號，切勿填入真實帳號。細節請見 [PRIVACY.md](../../../PRIVACY.md)。

## 可以測試閉源的私有 App 嗎？

可以。在私有儲存庫執行此工作流程，搭配具備唯讀權限的 `SOURCE_REPO_TOKEN` 存取你的 App 儲存庫，或直接將 `android_build` 與 `ios_build` 指向預先建置的 APK 或 `.app`。請留意私有儲存庫會消耗你的 Actions 分鐘數，其中 macOS 分鐘數以 10 倍計算。

## 可以自訂自己的測試角色嗎？

可以。每個角色只需在 [personas.json](../../../personas.json) 裡寫幾行設定：裝置型號、作業系統版本、語言、字體大小、深色模式、定位、角色背景與想完成的目標。`device` 內另提供選用設定：`"increase_contrast": true`（iOS 提高對比度、Android 高對比文字）、`"reduce_motion": true`（iOS 與網頁：Android 模擬器預設即已關閉動畫）、`"color_filter"`（`"protanopia"`、`"deuteranopia"` 或 `"tritanopia"`，套用於 Android、iOS 與網頁截圖）以及 `"network"`（`"slow"` 或 `"flaky"`，僅限 Android 模擬器）。

## 它可能會在哪些地方出錯？

代理偶爾會誤讀畫面：在 LocalSend 的 20 位代理中，有 3 位把 Simulator 內建的英文鍵盤當成了 App 的一部分。每位代理幾分鐘的探索能覆蓋主要路徑，無法走遍大型 App 的每個角落。每筆發現都附有編號截圖，建議在正式開立 Issue 前先過目確認。

## 使用限制

- 公開儲存庫可免費使用 GitHub 執行器：同時約可執行 20 個工作，其中 macOS 最多 5 個。
- 若使用設有 5 小時用量上限的方案，20 位代理可能在約 15 分鐘內用完額度：建議分批為每次 6–10 位執行。
- GitHub 託管執行器適用於該儲存庫自身的專案。若要測試閉源 App，請在你的私有儲存庫或自己的 Mac 上執行工作流程。

## 運作原理

<p align="center"><img src="../../../assets/how-it-works.svg" alt="運作流程：單一工作流程建置 App，接著為每個角色啟動一台模擬器與一位代理，產出加密報告，最後於你的本機彙整摘要" width="100%"></p>

- **測試角色（Personas）** 負責設定裝置環境：機型、OS 版本、字體大小、深色模式、語言與定位。
- **每位代理配備三種工具**：檢視畫面（附帶點擊座標）、手勢操作、文字輸入。
- **每頁執行無障礙檢查**：偵測缺少名稱的控制項，以及小於 48 dp（Android）或 44 pt（iOS）的觸控目標，交由代理對照截圖覆核。
- **結果全程加密**：公開儲存庫的日誌對外可見，因此所有產出都以你的金鑰加密保護。
- **封鎖分析追蹤**：於手機內部阻擋統計網域，確保測試不會污染你的正式數據。
- **本機產出單一摘要**：描述相同問題的報告會在不呼叫模型的情況下自動合併，每筆問題均標明佐證來源（[docs/triage.md](../../../docs/triage.md)）。啟用 `SUMMARY_GROUPING=1` 時，Claude 會替相同 Bug 歸類分組（透過你的 Claude 登入執行單次呼叫），讓你一眼看出多少角色遇到同一問題、以及各角色分別抓到哪類缺陷。設定 `SUMMARY_WEBHOOK_URL` 後，也會僅從你的本機發送精簡版通知至 Slack 或 Discord Webhook。
- **在本機起草 Issue**：執行 `python3 scripts/draft_issues.py runs/<id>` 可依據 `SUMMARY.md` 為每筆發現預覽 GitHub Issue 草稿，加上 `--create --repo OWNER/REPO` 即可透過 `gh` 建立你確認過的項目。
- **每次推送自動測試**：免手機離線執行無障礙檢查、角色矩陣、摘要彙整與結果加密驗證（[tests/](../../../tests/)）。

## 為什麼不用 Maestro、Appium 或 agent-device？

那些工具執行的是你事先寫好的測試腳本；這群代理則負責發掘沒人想到要測的問題。

| | mobile-agent-testers | Maestro、Appium、Detox、E2E |
|---|---|---|
| 你需要寫什麼 | 不用寫：從清單挑選角色即可 | 流程檔或測試程式碼 |
| 能抓到什麼 | 流程中斷、靜默錯誤、漏翻語系、大字體破版、深色模式異常、令人困惑的文案 | 每個測試明確檢查的項目 |
| 每次執行結果一致嗎 | 不一致：每次皆自由探索，請檢視截圖確認 | 一致 |

[agent-device](https://github.com/callstackincubator/agent-device) 是讓單一寫程式的代理操控單一台模擬器；本專案則是跑完一整場測試：自動建置 App、替每個角色配置獨立裝置，並彙整加密報告。建議在發版前交給代理探索，回歸測試則繼續交給腳本化流程。

與 Firebase Test Lab Robo、mobile-mcp、phonedriver 及真人 Beta 測試員的完整比較請見 [docs/compare.md](../../../docs/compare.md)。
