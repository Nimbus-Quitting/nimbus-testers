<div align="center">

<img src="../../assets/logo.svg" alt="" width="96" height="96">

# mobile-agent-testers

**20 位 AI 測試員，在 20 支不同的手機上，透過 GitHub 免費執行器並行測試。**

[![Tests](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml/badge.svg)](https://github.com/pierridotite/mobile-agent-testers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/pierridotite/mobile-agent-testers?style=flat)](https://github.com/pierridotite/mobile-agent-testers/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](../../LICENSE)
![iOS + Android](https://img.shields.io/badge/platforms-iOS%20%2B%20Android-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)
[![Paper](https://img.shields.io/badge/paper-Explore--Compile--Replay-18181B)](https://doi.org/10.5281/zenodo.24565285)

**[應用範例](docs/examples.md)** · **[儀表板展示](https://pierridotite.github.io/mobile-agent-testers/)** · **[比較](../../docs/compare.md)** · **[常見問題](docs/faq.md)** · **[測試角色](../../personas.json)** · **[參與貢獻](../../CONTRIBUTING.md)**

<sub>[English](../../README.md) · [简体中文](../zh-CN/README.md) · [日本語](../ja/README.md) · [Español](../es/README.md) · [Português](../pt-BR/README.md) · [Tiếng Việt](../vi/README.md) · [Türkçe](../tr/README.md) · [Deutsch](../de/README.md) · [हिन्दी](../hi/README.md) · [한국어](../ko/README.md) · [العربية](../ar/README.md) · [Русский](../ru/README.md) · [Bahasa Indonesia](../id/README.md) · [Italiano](../it/README.md) · [Svenska](../sv/README.md) · [Polski](../pl/README.md) · [Shqip](../sq/README.md) · 繁體中文</sub>

<sub>基於 ECR 的 AI 代理測試系列：**mobile-agent-testers** · [web-agent-testers](https://github.com/pierridotite/web-agent-testers) · [Explore-Compile-Replay](https://github.com/pierridotite/explore-compile-replay) · [首頁](https://pierridotite.github.io/explore-compile-replay/)</sub>

<a href="https://www.linkedin.com/in/pierre-raffalli/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/linkedin-follow-dark.svg"><img src="../../assets/linkedin-follow-light.svg" alt="在 LinkedIn 上追蹤 Pierre Raffalli" width="250" height="40"></picture></a>
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="在 Zenodo 閱讀 ECR 論文" width="250" height="40"></picture></a><br>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>
<a href="https://trendshift.io/repositories/371956?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-371956" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/371956/daily?language=Python" alt="pierridotite%2Fmobile-agent-testers | Trendshift" width="250" height="55"/></a>

</div>

<p align="center"><a href="../../assets/launch-video.mp4"><img src="../../assets/launch-video.gif" alt="發表影片，長 26 秒。前半段為 20 位 AI 測試員同時操作 LocalSend 的真實螢幕錄影：10 台 Android 模擬器與 10 台 iOS Simulator，涵蓋 14 種語言，每支手機都顯示各自回報的問題數，共計 103 筆。後半段展示儀表板上的範例 App 畫面地圖：每個畫面、每位測試員各自的彩色路徑線、將 Bug 轉成測試，以及不呼叫模型直接重播的路徑。點擊開啟有聲影片。" width="100%"></a><br>

**簡而言之。** 每位測試員都是一個 Claude Code 代理，在 GitHub Actions 上擁有獨立的 Android 模擬器或 iOS Simulator。它會扮演特定角色（使用瑞典語且開到最大字體的 iPhone SE、字體放大至 200% 的 Pixel 7、德語 iPad、由右至左排版的阿拉伯語……），像新使用者一樣操作你的 App，或依照你指定的功能進行測試，並附上截圖撰寫 Bug 報告，找出沒人想到要去測的問題。支援 Flutter、React Native、Expo、原生 Kotlin 與 Swift、Kotlin Multiplatform、Capacitor 以及 .NET MAUI。

**它不是什麼。** 它不能取代付款、登入或資料完整性的 E2E 測試：代理執行不具確定性，回報結果也可能誤判，因此請維持非阻斷式運作。它不保證測試覆蓋率，不是效能或安全性測試工具，也並非免維護：任務簡報（brief）與保留下來的操作軌跡需隨你的 App 一同更新。[docs/scope.md](../../docs/scope.md)


> [!TIP]
> **想測試網站嗎？** [web-agent-testers](https://github.com/pierridotite/web-agent-testers) 透過 Claude Code 在桌面與手機瀏覽器中執行角色測試員，並把每條探索路徑轉換為 Playwright 測試。

## 快速開始

```bash
gh repo create my-testers --public --template pierridotite/mobile-agent-testers --clone
cd my-testers && ./setup.sh           # key pair + secrets + Claude token (Windows: .\setup.ps1)
gh workflow run agent-testers.yml     # demo: 2 Android + 2 iOS testers, ~20 min
bash scripts/collect.sh <run id>      # decrypts reports, writes runs/<id>/SUMMARY.md
```

接著套用到你自己的 App：

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

或者讓 Claude 直接幫你設定：先執行 `/plugin marketplace add pierridotite/mobile-agent-testers`，再執行 `/plugin install mobile-agent-testers@mobile-agent-testers`。

所有輸入參數（建置方式、任務簡報、Bug 報告、低成本模型、建置參數、錄影）與支援框架請見 [docs/configuration.md](docs/configuration.md)。

<details>
<summary>範例執行能找到什麼</summary>

範例 App 內含 [11 個刻意埋入的 Bug](../../demo-app/BUGS.md)。在[一次執行](../../docs/runs/)中，4 位範例測試員找出了其中 9 個（每位代理花費 2 到 7 分鐘，整次含建置約 21 分鐘），還另外抓到沒人刻意埋入的真實問題（Android 導覽列遮住按鈕、重新啟動後資料未保留）。4 位測試員合計模型用量為 $0.87。

</details>

## 成本、時間與限制

以下數據實測自兩場規模最大的公開執行紀錄中全部 30 位 Sonnet 代理（[LocalSend](../../docs/runs/localsend-20.md)、[AnkiDroid](../../docs/runs/ankidroid-10.md)），每一位皆計入統計：

- **每支手機的模型用量：** 中位數 $0.27、第 90 百分位數 $0.48、最高 $0.56。自 12 月實作快取與工具精簡後，同一批 LocalSend 代理每位僅需 $0.14（[成本紀錄](../../docs/runs/cost-2026-12.md)）。若使用 Claude 訂閱方案，則改為計入方案額度而非額外收費。
- **每支手機的代理耗時：** 中位數 4 分鐘、第 90 百分位數 8 分鐘，另加各裝置的建置與開機時間。公開儲存庫可免費使用 GitHub 執行器；若是私有儲存庫，macOS 分鐘數將以 10 倍計費。
- **中止規則：** 每位代理上限為 $3 與 400 回合，連續 12 張截圖沒有新畫面即停止截圖，每個工作最長 120 分鐘，並列於 `block_hosts` 的網域會在手機內部直接阻擋。工作流程預設僅發出警告，除非你自行設定判定失敗的條件（[docs/ci.md](../../docs/ci.md)）。
- **重複執行穩定度：** 同一批 10 個角色連跑兩次的成本分別為 $2.19 與 $2.08；保留下來的路徑在未修改的建置上重播，140 次中有 137 次重現了原紀錄結果；來自測試環境設定而非 App 本身的報告在 LocalSend 佔 103 筆中的 4 筆、在 AnkiDroid 佔 83 筆中的 17 筆。兩次獨立探索是否會找到相同的 Bug 則尚未量化。每筆數據與對應執行紀錄詳見[可靠性紀錄](../../docs/reliability.md)。

最常出錯的情況，以及每種異常如何明確呈現在執行頁面上而非靜默通過，請見 [docs/failure-modes.md](../../docs/failure-modes.md)。代理路徑重播目前仍屬實驗功能：在 LocalSend 上 10 條路徑有 4 條首次即重播成功，在 AnkiDroid 上則是 10 條中 0 條，因為僅在首次啟動顯示的畫面會阻斷重播。

## 安全性與資料

受測 App 一律視為不可信。每位代理僅能使用任務簡報允許的工具（在專屬的一次性模擬器上執行 `adb`、截圖腳本、輸入腳本），且只能寫入 `results/` 目錄。報告、截圖與軌跡都會在執行器上以你的公鑰加密；公開日誌僅印出數量與狀態。無須額外架設伺服器，也不會改動你的 App 程式碼。元件架構與信任邊界詳見 [docs/architecture.md](../../docs/architecture.md)；回報安全漏洞請見 [SECURITY.md](../../SECURITY.md)。

本工具亦具備自我測試：每次推送都會在 Python 3.9 與 3.13 上執行 587 項離線測試，其中約 90 項專門驗證上述安全邊界（封存檔內的符號連結與 `..` 路徑、XML 實體、避免密鑰外洩於命令列、代理允許的工具清單）。[docs/self-tests.md](../../docs/self-tests.md)

## 導入方式

1. **影子模式（Shadow）：** 在 CI 管線之外，手動或排程對發行建置執行測試。閱讀報告並評估這些發現是否值得投入成本。
2. **分類篩選（Triage）：** 保留能抓出真實問題的角色，針對核心功能撰寫任務簡報，並把已確認的發現轉為 Issue（[scripts/draft_issues.py](../../scripts/draft_issues.py)）。
3. **編譯與重播（Compile and replay）**（Android，實驗性）：把值得長期把關的 Bug 編譯成不呼叫模型即可重播的 [Maestro](https://maestro.dev) 流程（[docs/replay.md](../../docs/replay.md)）。

支援版本（Python、模擬器 API 等級、iOS、Xcode、Maestro、Playwright、Claude Code）與更新方式見 [docs/support.md](../../docs/support.md)。若要移除，直接刪除儲存庫與對應 Secrets 即可；既有報告、問題發現與已編譯流程皆不依賴本工具，仍可正常閱讀（[退出成本](../../docs/support.md#exit-cost)）。

## 功能介紹

每個測試角色都會像新使用者般探索你的 App，並附上編號截圖回報阻礙體驗的問題。每次執行也能設定為完整測試單一功能、重現既有 Bug 報告、產出改進建議報告、比較兩個版本，或在手機瀏覽器測試網站。透過上述輸入參數指定單次執行的用途。

<details>
<summary>六種使用模式一覽</summary>

| 用途 | 產出內容 |
|---|---|
| **像新使用者一樣探索**（預設） | 每個角色嘗試達成自己的目標，並附編號截圖回報途中遇到的障礙。 |
| **端到端測試單一功能** | 由你的任務簡報引導每位代理走完完整流程：點擊、滑動、輸入、重新開啟、Deep Link。[AnkiDroid 的簡報](../../briefs/ankidroid.md)就找出了新增卡片時「背面」欄位被鍵盤遮住的問題。 |
| **重現 Bug 報告** | 每支手機以「是」、「否」或「無法判定」作答並附截圖（[簡報](../../briefs/reproduce.md)）。 |
| **取得改進建議報告** | 紀錄每個角色在哪裡猶豫、原本預期看到什麼，以及建議優先調整項目（[簡報](../../briefs/improve.md)）。 |
| **比較兩個版本** | 在兩個分支或建置上執行相同角色，產出單一對照表呈現目標達成率、評分與問題差異（[操作方式](../../docs/compare-versions.md)）。 |
| **在手機上測試網站** | 讓相同角色透過手機瀏覽器測試任何網站或 Web App，並於免費 Linux 執行器上執行（[設定說明](docs/configuration.md)）。 |

</details>

任何相容 Anthropic API 的模型皆可使用，從 Claude Haiku 到 OpenRouter、DeepSeek、Kimi、GLM、MiniMax 或 Qwen 都可以；測試發現的品質取決於模型解讀截圖的能力（[docs/cheaper-models.md](../../docs/cheaper-models.md)）。Maestro 與 Appium 負責執行你寫好的腳本，而這些代理專門尋找沒人想到要測的盲點（[詳細比較](../../docs/compare.md)）。

## 在一張地圖上看遍所有畫面

<a href="https://pierridotite.github.io/mobile-agent-testers/"><img src="../../assets/dashboard.png" alt="LocalSend 畫面地圖：每個畫面以卡片呈現，自啟動畫面由左至右展開，每位測試員以不同顏色線條標記路徑，僅由機器人走過的路徑以虛線顯示，右側附有總覽" width="100%"></a>

儀表板會彙整測試員走過的每個畫面，用專屬顏色畫出各自路徑，並以熱區圖標示點擊分布。你可以從裝置選單切換手機或平板外框檢視對應畫面與點擊熱區，也能在畫面上留言，或直接把畫面上的問題轉成驗證檢查。

<p align="center"><a href="https://pierridotite.github.io/mobile-agent-testers/"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/demo-try-dark.svg"><img src="../../assets/demo-try-light.svg" alt="在瀏覽器中試用線上展示" width="190" height="54"></picture></a></p>

檢視你自己的執行結果：`python3 scripts/dashboard.py runs/<id>`。全程僅在你的本機運作，測試資料不會外傳（[docs/dashboard.md](../../docs/dashboard.md)）。

## 每個 Bug 都變成測試

找到 Bug 的測試員，走過的往往是手寫腳本想不到的路徑。每位 Android 測試員都會將這段路徑保存為軌跡，且每次點擊都以手指底下的介面元件命名。加上 `-f replay_path=true` 後，代理結束時會在同一支手機上立刻不呼叫模型重播該路徑。只要在地圖上加上驗證檢查，該 Bug 就會成為自動化測試的一部分：問題仍在時重播回報 `bug`，修復後則回報 `fixed`（[docs/replay.md](../../docs/replay.md)）。

這些軌跡採用我的開放格式 Explore-Compile-Replay（ECR），可將代理探索路徑編譯為 [Maestro](https://maestro.dev) 流程（目前僅支援 Android）。ECR 設有獨立儲存庫與研究論文，並以這群測試員在 LocalSend 錄製的軌跡進行實測：所有刻意注入的回歸缺陷均無一誤判通過，而在文字改寫導致失效的 26 條軌跡中，有 25 條的單步修復方案獲得採納。

<p align="center">
<a href="https://doi.org/10.5281/zenodo.24565285"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/paper-button-dark.svg"><img src="../../assets/paper-button-light.svg" alt="在 Zenodo 閱讀 ECR 論文" width="250" height="40"></picture></a>
<a href="https://github.com/pierridotite/explore-compile-replay"><picture><source media="(prefers-color-scheme: dark)" srcset="../../assets/ecr-repo-button-dark.svg"><img src="../../assets/ecr-repo-button-light.svg" alt="在 GitHub 開啟 ECR 儲存庫" width="250" height="40"></picture></a>
</p>

<details>
<summary>引用本論文（BibTeX）</summary>

```bibtex
@misc{raffalli2026ecr,
  title     = {Explore, Compile, Replay: Turning Persona-Driven Agent Explorations into Deterministic Tests},
  author    = {Raffalli, Pierre},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24565285},
  url       = {https://doi.org/10.5281/zenodo.24565285},
  note      = {Preprint}
}
```

</details>

## 真實執行紀錄

以下皆為未預先埋入任何 Bug 的真實開源 App 測試。在 [LocalSend](https://github.com/localsend/localsend)（Flutter，10 萬星）上，20 支橫跨 14 種語言的手機在 69 分鐘內找出了 46 個不重複的 Bug，模型用量僅 $4.62。其中一個屬於阻斷性問題：在瑞典語且最大字體的 iPhone SE 上，完全無法傳送文字訊息。

<details>
<summary>三場實測：LocalSend、AnkiDroid、Flutter 官方動畫範例</summary>

| App | 手機數量 | 代理發現的問題 | 耗時與模型用量 |
|---|---|---|---|
| [LocalSend](https://github.com/localsend/localsend)（Flutter，10 萬星） | 20 支：10 Android、10 iOS、14 種語言 | 46 個不重複 Bug，含 1 個阻斷性問題：瑞典語最大字體的 iPhone SE 上完全無法傳送文字訊息 | 69 分鐘，$4.62 |
| [AnkiDroid](https://github.com/ankidroid/Anki-Android)（Kotlin，1.2 萬星，正式版 APK） | 10 支 Android | 43 個不重複問題，包含 200% 字體下作答按鈕被裁切一半，以及三種語系下「Get started」仍顯示英文 | 不到 10 分鐘，$4.69 |
| [Flutter 動畫範例](https://github.com/flutter/packages/tree/main/packages/animations/example) | 1 支 Android、1 支 iOS | 兩位代理各自獨立回報同一處拼字錯誤，且發現 App 忽略深色模式 | 19 分鐘，$0.47 |

</details>

LocalSend 找出的 46 個 Bug 裡，有 34 個與字體大小或無障礙無關，涵蓋流程中斷、靜默失敗、漏翻語系與平板排版異常。完整截圖、每筆發現與可重現的執行指令都在 [docs/examples.md](docs/examples.md)。

**也在自己的 App 上跑過了嗎？** [歡迎加入這份清單](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=show-your-app.yml)：提供 App 名稱、測試手機、代理發現的問題，以及公開連結（你的執行頁面，或你在該 App 儲存庫開啟的 Issue）。已向上游回報 Bug 的 App 會優先列入。列名之後，別忘了把[專屬徽章](../../docs/share.md#the-badge)放進你的 README。

## 參與貢獻

這裡有[已整理好的待認領 Issue](https://github.com/pierridotite/mobile-agent-testers/issues/9)，其中包含不少 [good first issues](https://github.com/pierridotite/mobile-agent-testers/labels/good%20first%20issue)：新增測試角色、整合其他代理 CLI、GitLab CI、多語翻譯。認領前請先在 Issue 底下留言，避免與他人重複開發。[CONTRIBUTING.md](../../CONTRIBUTING.md) 說明了每項任務的起點與離線測試方式。PR 已合併或在自己的 App 上實測過了？[來分享你的成果](../../docs/share.md)。

## 團隊託管版（探索中）

本儲存庫的工作流程將持續免費、開源且功能完整。目前我正在探索針對私有 App 團隊的託管版本：內含 macOS 執行器（私有儲存庫在 GitHub 上每分鐘 macOS 額度以 10 倍計算），以及可供整個團隊（包含產品經理）共享報告的網頁儀表板。

這對你的團隊有幫助嗎？歡迎[回答三個問題](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=teams.yml)或[在 LinkedIn 上聯絡我](https://www.linkedin.com/in/pierre-raffalli/)。已經在你的 App 上跑過了嗎？[告訴我它找到了什麼、又有哪些地方卡關](https://github.com/pierridotite/mobile-agent-testers/issues/new?template=usage-feedback.yml)。

## Star 成長趨勢

<a href="https://star-history.com/#pierridotite/mobile-agent-testers&Date"><picture><source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date&theme=dark"><img src="https://api.star-history.com/svg?repos=pierridotite/mobile-agent-testers&type=Date" alt="Star History 圖表"></picture></a>

## 致謝

[Claude Code](https://docs.claude.com/en/docs/claude-code) ·
[AXe](https://github.com/cameroncooke/axe) ·
[android-emulator-runner](https://github.com/ReactiveCircus/android-emulator-runner)

## 貢獻者

感謝每一位參與貢獻的夥伴。也想一起幫忙嗎？[從這裡開始](../../CONTRIBUTING.md)。

<a href="https://github.com/pierridotite/mobile-agent-testers/graphs/contributors"><img src="https://contrib.rocks/image?repo=pierridotite/mobile-agent-testers" alt="貢獻者" /></a>

由 Pierre Raffalli 製作 · [LinkedIn](https://www.linkedin.com/in/pierre-raffalli/) · [GitHub](https://github.com/pierridotite) · MIT 授權條款
