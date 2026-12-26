"""把遊戲原始檔（Artifact 版 index.html）轉成 App 版放到 web/。用法：python3 scripts/import_game.py <index.html>"""
import re,sys,glob,os,shutil
s=open(sys.argv[1],encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
# 字型改用內建檔，離線可用
s=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis[^>]+>','<link rel="stylesheet" href="fonts/huninn.css">\n<script src="native.js"></script>\n<script src="ads.js"></script>',s,count=1)
s=re.sub(r'<meta name="claude:search"[^>]*>\n','',s)
# 瀏海與狀態列
s=s.replace('env(safe-area-inset-top,0px)','var(--sat)').replace('env(safe-area-inset-bottom,0px)','var(--sab)')
r(':root{color-scheme:light;',':root{--sat:var(--safe-area-inset-top,env(safe-area-inset-top,0px));--sab:var(--safe-area-inset-bottom,env(safe-area-inset-bottom,0px));color-scheme:light;')
r('background:repeating-linear-gradient(90deg,#e5322d 0 26px,#fffaf0 26px 52px)','background:linear-gradient(#c9221e 0 0) top/100% var(--sat) no-repeat,repeating-linear-gradient(90deg,#e5322d 0 26px,#fffaf0 26px 52px)')
# 震動、存檔接原生
r("const buzz=n=>{try{","const buzz=n=>{if(S.mv)return;if(window.__buzz)return window.__buzz(n);try{")
r("localStorage.setItem('crispy1',JSON.stringify(S))","const j=JSON.stringify(S);localStorage.setItem('crispy1',j);window.__saved?.(j)")
# 靜音與隱私
r("function wake(){\n","function wake(){\n if(S.ms){ac?.suspend();return}\n")
r("</div><button class=\"wide\" id=\"apply\">","</div><fieldset><legend>設定</legend><div class=\"opt\" style=\"grid-template-columns:1fr 1fr\"><label><input type=\"checkbox\" id=\"snd\" checked>聲音</label><label><input type=\"checkbox\" id=\"vib\" checked>震動</label></div></fieldset><button class=\"wide\" id=\"apply\">")
r("用這鍋裹下去</button></dialog>","用這鍋裹下去</button><p style=\"font-size:14px;margin-top:14px\">隱私：進度和你打的字只存在這支手機，不會上傳，不蒐集任何個人資料。</p></dialog>")
r('<p>廣告位置（試玩版示意）</p>','<p>廣告</p>')
r("$('mixer').showModal()};","$('snd').checked=!S.ms;$('vib').checked=!S.mv;$('mixer').showModal()};\n$('snd').onchange=()=>{S.ms=$('snd').checked?0:1;save();wake()};$('vib').onchange=()=>{S.mv=$('vib').checked?0:1;save();buzz(40)};\ndocument.addEventListener('visibilitychange',()=>{if(document.hidden){for(const id of[...hands.keys()])lift(id);ac?.suspend()}else if(!S.ms)ac?.resume()});")
r('不蒐集任何個人資料。','我們不蒐集你的個人資料；看短片時由 Google AdMob 播放廣告。')
open('web/index.html','w',encoding='utf-8').write(s)
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'art.js'),'web/art.js')
# 字型
css=open('node_modules/@fontsource/huninn/400.css').read()
css=re.sub(r",\s*url\([^)]*\.woff\)\s*format\(['\"]woff['\"]\)",'',css).replace('./files/','')
os.makedirs('web/fonts',exist_ok=True)
for f in set(re.findall(r'url\(([^)]+)\)',css)): shutil.copy('node_modules/@fontsource/huninn/files/'+f,'web/fonts/'+f)
open('web/fonts/huninn.css','w').write(css)
assert 'https://' not in re.sub(r'http://www\.w3\.org\S*','',s),'還有外部連結'
print('ok',len(s),len(os.listdir('web/fonts')))
