"""綠底小吃圖 → art.js（去背、取輪廓、補邊、壓成 webp）。用法：python3 make_art.py <圖片資料夾> <art.js>"""
import cv2,numpy as np,sys,os,json,base64,glob
src,out=sys.argv[1:3];ART={}
def load(p):
    im=cv2.imread(p)[:,:,:3].astype(np.int16);b,g,r=im[...,0],im[...,1],im[...,2]
    key=((g-np.maximum(r,b))>60).astype(np.uint8)
    fg=1-key;n,l,st,_=cv2.connectedComponentsWithStats(fg,8);fg=(l==1+st[1:,4].argmax()).astype(np.uint8)
    h=fg.copy();ff=np.zeros((h.shape[0]+2,h.shape[1]+2),np.uint8);bgm=(1-fg).astype(np.uint8);cv2.floodFill(bgm,ff,(0,0),2);fg=(bgm!=2).astype(np.uint8)
    return im,fg
for p in sorted(glob.glob(src+'/*.png')):
    k=os.path.basename(p)[:-4]
    im,fg=load(p);ys,xs=np.where(fg);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();s=min(300/(x1-x0),284/(y1-y0));cx,cy=(x0+x1)/2,(y0+y1)/2;z=1024/360
    M=np.float32([[s*z,0,512-cx*s*z],[0,s*z,512-cy*s*z]])
    core=cv2.erode(fg,np.ones((7,7),np.uint8))   # 去掉綠邊
    col=im.astype(np.uint8);_,lab=cv2.distanceTransformWithLabels(1-core,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ii=np.zeros(lab.max()+1,np.int64);yy,xx=np.where(core);ii[lab[yy,xx]]=yy*im.shape[1]+xx;fill=col.reshape(-1,3)[ii[lab]]
    t=cv2.warpAffine(fill,M,(1024,1024),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
    ok,w=cv2.imencode('.webp',t,[cv2.IMWRITE_WEBP_QUALITY,84]);u='data:image/webp;base64,'+base64.b64encode(w).decode()
    if k.endswith('_back'): ART.setdefault(k[:-5],{})['back']=u;continue
    m=cv2.warpAffine(fg*255,M,(1024,1024));R=[]
    for i in range(360):
        a=i/360*2*np.pi;rr=np.arange(0,520,.5);px=np.clip(512+rr*np.cos(a),0,1023).astype(int);py=np.clip(512+rr*np.sin(a),0,1023).astype(int);R.append(rr[m[py,px]>127].max()/z)
    R=np.array(R);R=np.convolve(np.r_[R[-3:],R,R[:3]],np.array([1,2,3,4,3,2,1])/16,'valid')
    ART.setdefault(k,{}).update(img=u,R=[round(float(v),1) for v in R]);print(k,len(w)//1024,'KB')
open(out,'w').write('/* 由 make_art.py 產生 */\nwindow.ART='+json.dumps(ART,separators=(',',':'))+';\n')
