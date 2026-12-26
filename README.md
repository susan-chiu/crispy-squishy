# 脆皮捏捏

台灣小吃主題的捏捏解壓遊戲。Capacitor 8，Android＋iOS，完全離線。

- `web/`：遊戲本體（App 內容）
- `android/`、`ios/`：原生專案（targetSdk 36；iPhone 專用、直向）
- `codemagic.yaml`：雲端打包，兩個流程都要手動按 Start new build
- `store/`：商店文案、問卷答案、圖示、截圖
- `docs/privacy.html`：隱私權政策

## 打包
**Android**：Codemagic → Add application → 選這個 repo → Other → 跑「脆皮捏捏 Android（AAB）」→ 下載 .aab → 第一版到 Play Console 手動上傳到內部測試。
簽章共用謎匣的上傳金鑰，Codemagic 裡已經有。

**iOS**：
1. Apple Developer 新增 App ID `com.susanchiu.crispysquishy`，建立 App Store 描述檔
2. App Store Connect 新增 App，把 Apple ID 那串數字填進 `codemagic.yaml` 的 `APP_STORE_APPLE_ID`
3. Codemagic → Code signing identities → 抓取描述檔
4. 跑「脆皮捏捏 iOS（TestFlight）」

## 更新遊戲內容
`python3 scripts/import_game.py 新的index.html`，改 `VERSION_NAME`（Android）與 `MARKETING_VERSION`（iOS），再打包。
