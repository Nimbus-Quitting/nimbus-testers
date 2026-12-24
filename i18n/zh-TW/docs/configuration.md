# 測試你自己的 App

[English](../../../docs/configuration.md) · [简体中文](../../zh-CN/docs/configuration.md) · [日本語](../../ja/docs/configuration.md) · [Español](../../es/docs/configuration.md) · [Português](../../pt-BR/docs/configuration.md) · [Tiếng Việt](../../vi/docs/configuration.md) · [Türkçe](../../tr/docs/configuration.md) · [Deutsch](../../de/docs/configuration.md) · [हिन्दी](../../hi/docs/configuration.md) · [한국어](../../ko/docs/configuration.md) · [العربية](../../ar/docs/configuration.md) · [Русский](../../ru/docs/configuration.md) · [Bahasa Indonesia](../../id/docs/configuration.md) · [Italiano](../../it/docs/configuration.md) · [Svenska](../../sv/docs/configuration.md) · [Polski](../../pl/docs/configuration.md) · [Shqip](../../sq/docs/configuration.md) · 繁體中文

```bash
gh workflow run agent-testers.yml -f source_repo=you/app -f app_id=com.you.app \
  -f android_personas=anna,malik -f ios_personas=clara,jonas
```

| 輸入參數 | 說明 |
|---|---|
| `source_repo`, `ref` | App 儲存庫與分支（留空＝本儲存庫）。若是私有儲存庫，請新增唯讀的 `SOURCE_REPO_TOKEN` Secret |
| `app_dir`, `app_id` | App 目錄、Android package／iOS bundle id（若另一平台使用不同識別碼，會自動從建置好的 App 讀取） |
| `android_personas`, `ios_personas` | 取自 [personas.json](../../../personas.json) 的角色 ID（每個角色一台手機）、`all`，或填入 `none` 略過該平台。內建 20 個現成角色：涵蓋 14 種語言、由右至左排版、平板裝置、從小字到最大無障礙字體、提高對比度、減少動態效果、色盲濾鏡與不穩定網路 |
| `brief` | 代理任務說明：[AGENT_BRIEF.md](../../../AGENT_BRIEF.md) 用於自由探索、[briefs/improve.md](../../../briefs/improve.md) 用於產出改進建議報告、[briefs/map.md](../../../briefs/map.md) 用於找出所有畫面以繪製[儀表板](../../../docs/dashboard.md)地圖，或自訂針對單一功能的簡報 |
| `bug_report` | 改以重現指定 Bug 取代自由探索：可傳入 Issue（`owner/repo#123` 或網址）或文字重現步驟。每位代理都會在各自的裝置上逐步驗證（[briefs/reproduce.md](../../../briefs/reproduce.md)） |
| `web_personas`, `web_url` | 網頁測試角色 ID（`tom`、`amelie`、`lena`、`arjun`）、`all` 或 `none`（預設），以及待測網站網址。其他平台會保留預設值，若只想單純測網站，請一併設定 `android_personas=none` 與 `ios_personas=none`。 |
| `model`, `llm_base_url` | 預設為 `sonnet`；改用 `haiku` 可降低花費；亦可搭配 `LLM_API_KEY` Secret 接入任何相容 Anthropic 的 API；或於全平台使用 `codex:<model>`（搭配 `OPENAI_API_KEY` Secret）執行 Codex CLI、`gemini:<model>`（搭配 `GEMINI_API_KEY` Secret）執行 Gemini CLI、`opencode:<provider>/<model>`（搭配 `LLM_API_KEY` Secret）執行 OpenCode（[docs/cheaper-models.md](../../../docs/cheaper-models.md)） |
| `framework` | `auto`（預設）或強制指定下列其中一種框架 |
| `android_build` + `apk_path`, `ios_build` + `ios_app_path` | 自訂建置指令，或直接下載預先建置的 App（路徑相對於 `app_dir`） |
| `build_args` | 雙平台自動建置的額外參數，例如 Flutter 的 `--dart-define=API_URL=https://staging.example.com`（其餘框架則為 Gradle 與 xcodebuild 參數）。機密金鑰請放入 `BUILD_ARGS` Secret，因為公開儲存庫的執行輸入皆為公開可見。App 自身的建置腳本也能讀取該 Secret，因此請使用短期或測試環境金鑰，切勿放入長期金鑰 |
| `block_hosts` | 測試期間於裝置內封鎖的分析追蹤網域 |
| `record_video` | 錄製每支手機的操作螢幕畫面，並與報告一同加密 |
| `replay_path` | 實驗性功能（Android）：每位代理結束後，於同一支手機上不呼叫模型直接重播其路徑（[docs/replay.md](../../../docs/replay.md)） |
| `replay_traces`, `replay_times` | 實驗性功能（Android）：不啟動代理。將儲存庫指定目錄中保留的軌跡，在每個角色的手機上不呼叫模型各重播 `replay_times` 次（預設 20 次）（[docs/replay.md](../../../docs/replay.md#replay-kept-traces-many-times)） |
| `map` | 實驗性功能（Android）：先建立所有畫面的地圖。`robot`：純機器人無模型探索，免費；`robot+agent`：先跑機器人，僅對無法通過的表單出動代理；`robot+haiku`：同前，但先以 Haiku 嘗試，僅在 Haiku 無法開啟新畫面時才改用你指定的模型；`changes`：不呼叫模型，比對相較於保留地圖的變化並將保留軌跡各重播一次。請搭配單一角色使用（[docs/dashboard.md](../../../docs/dashboard.md)） |

**開箱即支援的框架**（自動偵測）：

| 框架 | Android | iOS Simulator |
|---|---|---|
| Flutter | `flutter build apk --debug` | `flutter build ios --simulator` |
| React Native / Expo | Gradle release | Xcode, arm64 |
| 原生 Kotlin / Java、Swift / Objective-C | Gradle debug | Xcode, arm64 |
| Kotlin Multiplatform | Gradle debug | iOS App 的 Xcode 專案 |
| Capacitor / Ionic | `cap sync` 後執行 Gradle debug | `cap sync` 後執行 Xcode |
| NativeScript（Beta） | `ns build android`（debug） | `ns build ios`（simulator） |
| .NET MAUI（Beta） | `dotnet publish` | 針對 `iossimulator-arm64` 執行 `dotnet build` |
| 其他框架 | `android_build` + `apk_path` | `ios_build` + `ios_app_path` |

代理透過螢幕截圖與無障礙樹（accessibility tree）讀取畫面，因此任何 UI 工具包都適用。替元件加上語意標籤（Flutter `Semantics`、`contentDescription`、`accessibilityLabel`）能讓代理的點擊目標更加精準。
