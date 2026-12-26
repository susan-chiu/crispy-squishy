# 脆一下｜脆皮捏捏

台灣小吃主題的捏捏解壓遊戲。Capacitor 8，Android＋iOS，除獎勵廣告外可離線。

- `web/`：遊戲本體（App 內容）
- `android/`、`ios/`：原生專案（targetSdk 36；iPhone 專用、直向）
- `codemagic.yaml`：雲端打包，兩個流程都要手動按 Start new build
- `store/`：商店文案、問卷答案、圖示、截圖
- `docs/privacy.html`：隱私權政策

## 打包
**Android**：Codemagic → Add application → 選這個 repo → Other → 跑「脆一下 Android（AAB）」→ 下載 .aab → 第一版到 Play Console 手動上傳到內部測試。
簽章共用謎匣的上傳金鑰，Codemagic 裡已經有。

**iOS**：
1. Apple Developer 新增 App ID `com.susanchiu.crispysquishy`，建立 App Store 描述檔
2. App Store Connect 新增 App，把 Apple ID 那串數字填進 `codemagic.yaml` 的 `APP_STORE_APPLE_ID`
3. Codemagic → Code signing identities → 抓取描述檔
4. 跑「脆一下 iOS（TestFlight）」

## 上架前一定要做：換掉測試廣告
現在是 Google 測試廣告 ID。到 AdMob 建立「脆一下」Android 與 iOS 兩個 App，各建一個「獎勵廣告」單元，照 `web/ads.js` 開頭的說明換掉。

## 小吃素材
綠底 PNG 放同一個資料夾，跑 `python3 scripts/make_art.py 資料夾 web/art.js`。

## 更新遊戲內容
`python3 scripts/import_game.py 新的index.html`，改 `VERSION_NAME`（Android）與 `MARKETING_VERSION`（iOS），再打包。
