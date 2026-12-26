/* 盲盒獎勵廣告（AdMob，App 專用）。每天第一顆免費，之後看完短片開一顆。
   目前是 Google 官方測試 ID，看得到「Test Ad」。上架前到 AdMob 建立 App 與「獎勵廣告」單元，換掉下面兩行 unit，
   App ID 則換 android/app/build.gradle 的 admobAppId 與 ios/App/App/Info.plist 的 GADApplicationIdentifier，最後把 TESTING 改成 false。 */
(function () {
  var C = window.Capacitor;
  if (!C || !C.isNativePlatform || !C.isNativePlatform()) return;
  // iOS 已換成正式獎勵單元；Android 還沒建好，先維持測試 ID。
  // Android 的正式 ID 換好後，把下面這行改成 var TESTING = false; 即可。
  var TESTING = C.getPlatform() !== 'ios';
  var UNIT = {
    android: 'ca-app-pub-3940256099942544/5224354917',
    ios: 'ca-app-pub-9380365042342904/2939224068'
  };
  var A = C.Plugins && C.Plugins.AdMob, ready = null;
  // 回傳 true＝看完了、false＝中途關掉、'none'＝現在沒有廣告
  window.__ad = async function () {
    if (!A) return 'none';
    var got = false, shown = false, subs = [], closed;
    var done = new Promise(function (r) { closed = r; });
    var on = async function (e, f) { subs.push(await A.addListener(e, f)); };
    try {
      ready = ready || A.initialize({ initializeForTesting: TESTING });
      await ready;
      await on('onRewardedVideoAdReward', function () { got = true; });
      await on('onRewardedVideoAdDismissed', function () { closed(); });
      await on('onRewardedVideoAdFailedToShow', function () { closed(); });
      // npa：只播不依個人興趣投放的廣告，所以不需要 iPhone 的追蹤授權視窗
      await A.prepareRewardVideoAd({ adId: UNIT[C.getPlatform()] || UNIT.android, isTesting: TESTING, npa: true });
      shown = true;
      A.showRewardVideoAd().then(function () { got = true; }).catch(function () { closed(); });
      await done;
      return got;
    } catch (e) {
      ready = shown ? ready : null;
      return shown ? got : 'none';
    } finally {
      subs.forEach(function (s) { try { s && s.remove && s.remove(); } catch (e) {} });
    }
  };
})();
