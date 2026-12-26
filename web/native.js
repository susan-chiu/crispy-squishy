/* 只在手機 App 裡作用：震動、返回鍵、背景靜音、進度備份 */
(function () {
  var C = window.Capacitor;
  if (!C || !C.isNativePlatform || !C.isNativePlatform()) return;
  var P = C.Plugins || {}, KEY = 'crispy1', timer, lastBuzz = 0;
  // 震動：iPhone 沒有 navigator.vibrate，改走原生
  window.__buzz = function (n) {
    var now = Date.now(); if (now - lastBuzz < 35 || !P.Haptics) return; lastBuzz = now;
    var ms = Array.isArray(n) ? 60 : n;
    P.Haptics.impact({ style: ms >= 40 ? 'HEAVY' : ms >= 8 ? 'MEDIUM' : 'LIGHT' }).catch(function () {});
  };
  // 進度另存一份到系統偏好設定，避免手機清掉網頁暫存時歸零
  window.__saved = function (json) {
    clearTimeout(timer);
    timer = setTimeout(function () { if (P.Preferences) P.Preferences.set({ key: KEY, value: json }).catch(function () {}); }, 400);
  };
  // 主程式開機時會立刻存檔，所以要在它之前先判斷有沒有本機進度
  var had = false; try { had = !!localStorage.getItem(KEY); } catch (e) {}
  if (!had && P.Preferences) {
    var hold = window.__saved; window.__saved = null;
    P.Preferences.get({ key: KEY }).then(function (r) {
      if (r && r.value) { localStorage.setItem(KEY, r.value); location.reload(); } else window.__saved = hold;
    }).catch(function () { window.__saved = hold; });
  }
  // Android 返回鍵：先關視窗，再收攤，最後縮到背景
  if (P.App) P.App.addListener('backButton', function () {
    var d = [].slice.call(document.querySelectorAll('dialog[open]')).pop();
    if (d) return d.close();
    var o = document.getElementById('order');
    if (o && !o.hidden) return document.getElementById('quit').click();
    P.App.minimizeApp();
  });
})();
