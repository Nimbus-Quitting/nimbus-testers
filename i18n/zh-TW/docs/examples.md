# 應用範例

[English](../../../docs/examples.md) · [简体中文](../../zh-CN/docs/examples.md) · [日本語](../../ja/docs/examples.md) · [Español](../../es/docs/examples.md) · [Português](../../pt-BR/docs/examples.md) · [Tiếng Việt](../../vi/docs/examples.md) · [Türkçe](../../tr/docs/examples.md) · [Deutsch](../../de/docs/examples.md) · [हिन्दी](../../hi/docs/examples.md) · [한국어](../../ko/docs/examples.md) · [العربية](../../ar/docs/examples.md) · [Русский](../../ru/docs/examples.md) · [Bahasa Indonesia](../../id/docs/examples.md) · [Italiano](../../it/docs/examples.md) · [Svenska](../../sv/docs/examples.md) · [Polski](../../pl/docs/examples.md) · [Shqip](../../sq/docs/examples.md) · 繁體中文

以下皆為在真實開源 App 上的實測紀錄，未預先埋入任何缺陷。所有數據均來自[執行紀錄](../../../docs/runs/)，當中逐台裝置列出了每一份完整報告。

## 不只找出無障礙問題

大字體造成的破版截圖最吸睛，但那其實只佔代理回報的一小部分。每位角色都有自己的目標（「不靠英文完成一項任務」、「在每個輸入框填入土耳其文字元、Emoji 與超長文字」、「操作到一半切離 App 再回來」）並像新使用者一樣嘗試達成，因此一路上所有擋路的狀況都會被記下來：

- **流程中斷與靜默失敗**：裝置清單永遠停在載入中卻從不提示找不到裝置（20 支手機中有 12 支遇到）、傳送失敗只顯示「Error」、目標位址無回應時對話框無限等待、文字輸入對話框只要誤觸旁邊一下就把剛打好的字全丟掉。
- **新手引導與權限**：AnkiDroid 會卡住初始設定，要求先到系統頁面授予「所有檔案存取權限」卻完全沒有任何說明（10 位代理中有 8 位遇到）。
- **多語翻譯**：在葡萄牙語、西班牙語與日語手機上「Get started」仍維持英文；葡萄牙語將 `#` 分頁譯成「Jogo da velha」（井字遊戲）；阿拉伯語檔案大小顯示成「B 14」；日期格式硬顯示 ISO 格式而非手機在地格式；隱私權政策只有英文版。
- **文案細節**：Flutter 官方範例中的拼字錯誤、純文字訊息被算成「Files: 1」、主畫面上出現毫無解釋的「#16 #15」。
- **裝置適配**：平板只顯示擠成窄欄的手機版面、鍵盤遮住「取消」與「確認」按鈕、Android 導覽列蓋住清單最後幾筆項目、App 完全忽略深色模式。
- **資料持久化**：重新開啟後資料全部清空（範例 App）。

在 LocalSend 的 46 個 Bug 中，有 34 個與字體大小或無障礙毫無關聯。每份報告最後也會附上該角色的整體心得與滿分 10 分的評價（他們願意繼續留著這款 App 嗎？），因此一次測試不只能抓出壞掉的功能，更能看見新使用者究竟在哪裡迷路。

## LocalSend: 20 位代理、20 支裝置、14 種語言

<p align="center"><img src="../../../assets/real-findings-localsend-20.png" alt="四張出現 Flutter 溢位警告條紋的 LocalSend 畫面，各以紅框標示問題：字體 200% 的 Pixel 7 上六顆傳送按鈕全數溢位；瑞典語最大字體的 iPhone SE 上訊息對話框溢位 149 像素，把輸入框與確認鍵擠出畫面；德語 iPad Air 上新增按鈕超出卡片 114 像素；法語預設字體的 iPhone SE 上單列溢位 28 像素" width="100%"></p>

[LocalSend](https://github.com/localsend/localsend) 是擁有 10 萬顆星的 Flutter App。代理們找出了以下問題：

- 瑞典語、iOS 最大字體的 iPhone SE：訊息對話框溢位 149 px，導致輸入框與「確認」鍵掉出螢幕之外，完全無法傳送文字。
- Android 字體放大至 200% 的 Pixel 7：六顆「傳送」按鈕全數溢位，按鈕文字被攔腰截斷。在義大利語、第一級無障礙字體的 iPhone 16 Plus 上也出現相同問題。
- 德語大字體的 iPad Air：「Hinzufügen」超出卡片 114 px，設定項目的數值在單字中間硬生生斷行。
- 法語預設字體的 iPhone SE：「Recevoir via un lien」溢位 28 px 並遮住核取方塊。
- 西班牙語的 Pixel Tablet：鍵盤蓋住了位址對話框的「取消」與「確認」鍵。
- 手動傳送失敗時只顯示「Error」、「Erreur」、「Fehler」、「エラー」、「Hata」或「Erro」，未說明任何原因。在 iOS 上，目標位址無回應時對話框會一直停著且沒有進度顯示（三位代理各自回報）。

總計產出 103 份報告（1 個阻斷性問題、15 個嚴重問題）。經人工歸併後共 46 個不重複 Bug，其中大多數僅由單一支手機發現：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../../assets/bugs-per-phone-dark.svg">
  <img src="../../../assets/bugs-per-phone-light.svg" alt="LocalSend 的 46 個 Bug 中有 29 個僅由單一支手機發現，包含唯一的阻斷性問題。另有 6 個 Bug 被 2 支手機發現、6 個被 3 支發現，以及各有 1 個分別被 4、5、6、10 與 12 支手機發現：大字體下傳送按鈕溢位、缺少無障礙標籤的圖示按鈕、失敗只顯示 Error、設定值在字中斷行，以及永遠載入中的裝置清單。沒有任何單一 Bug 在 20 支手機中被超過 12 支同時遇到。" width="100%">
</picture>

從開始到最後一份報告共耗時 69 分鐘（免費方案同時執行 5 個 macOS 工作），20 支裝置合計模型用量為 $4.62。逐台裝置完整報告請見 [docs/runs/localsend-20.md](../../../docs/runs/localsend-20.md)。你也可以親自重跑一次：

```bash
gh workflow run agent-testers.yml -f source_repo=localsend/localsend -f app_dir=app \
  -f app_id=org.localsend.localsend_app -f android_personas=all -f ios_personas=all -f record_video=true
```

## AnkiDroid: 10 位代理，直接使用正式版 APK

<p align="center"><img src="../../../assets/real-findings-ankidroid.png" alt="四張 AnkiDroid 畫面，各以紅框標示問題：字體 200% 的 Pixel 7 上「重來」、「困難」、「良好」、「簡單」按鈕被裁切一半（附放大圖）；同一支手機的統計頁文字超出右邊界；葡萄牙語與日語歡迎畫面上的 Get started 按鈕仍顯示英文" width="100%"></p>

[AnkiDroid](https://github.com/ankidroid/Anki-Android) 是擁有 1.2 萬顆星的 Kotlin App。10 位代理在 10 台 Android 模擬器上直接下載 GitHub Release 的 APK 測試，完全免建置：

- Android 200% 字體的 Pixel 7：Again / Hard / Good / Easy 作答按鈕被裁切一半，統計頁面文字也超出右邊界。另一位代理也在 2.26 alpha 版上發現，開啟「Show large answer buttons」時兩排按鈕依舊被裁切。
- 系統設為葡萄牙語、西班牙語與日語的裝置上，歡迎畫面其餘部分皆已翻譯，唯獨「Get started」按鈕仍停留在英文（三位代理各自獨立發現）。

共計 83 份報告，整理後為 43 個不重複問題（其中 2 個源自 Android 10 與 11 模擬器映像檔中較舊的系統 WebView，而非 App 本身）。從啟動到最後一份報告不到 10 分鐘，10 支裝置合計模型用量 $4.69。完整報告見 [docs/runs/ankidroid-10.md](../../../docs/runs/ankidroid-10.md)。你也可以親自執行：

```bash
gh workflow run agent-testers.yml -f app_dir=. -f app_id=com.ichi2.anki -f brief=briefs/ankidroid.md \
  -f android_build="curl -fsSL -o anki.apk https://github.com/ankidroid/Anki-Android/releases/download/v2.25.3/AnkiDroid-2.25.3-full-universal.apk" \
  -f apk_path=anki.apk -f android_personas=all -f ios_personas=none -f block_hosts="ankiweb.net www.google-analytics.com"
```

## Flutter 官方動畫範例

<p align="center"><img src="../../../assets/real-finding-flutter.png" alt="停留在 Flutter 動畫範例同一個畫面的兩支手機（Pixel 7 與法語 iPhone SE），畫面上標圈了標題「Streamling your courses」：兩位代理各自獨立回報了這處拼字錯誤" width="100%"></p>

在 [flutter/packages 的範例 App](https://github.com/flutter/packages/tree/main/packages/animations/example) 中，Pixel 7 與法語 iPhone SE 上的兩位代理各自獨立回報了同一處拼字錯誤「Streamling your courses」（[第 110 行](https://github.com/flutter/packages/blob/main/packages/animations/example/lib/shared_axis_transition.dart#L110)），Android 測試員還留意到該 App 忽略了深色模式。耗時 19 分鐘，模型用量 $0.47。

也在你的 App 上跑過了嗎？[分享你的實測結果](https://github.com/pierridotite/mobile-agent-testers/issues/new?title=Finding:%20)，我們會將它收錄進[執行紀錄](../../../docs/runs/)。如果你是上述 App 的維護者並認為某筆回報有誤，歡迎開 Issue 告知，我們會修正並重新測試。
