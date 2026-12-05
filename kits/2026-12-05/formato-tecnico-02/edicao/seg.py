import cv2, numpy as np, mediapipe as mp, sys
from mediapipe.tasks.python import vision, BaseOptions
fala, poco, out = sys.argv[1:4]
W,H=1080,1920; ESC=0.52   # tamanho da Amanda
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(
    base_options=BaseOptions(model_asset_path="../reel01/seg.tflite"),running_mode=vision.RunningMode.VIDEO,output_confidence_masks=True))
cf=cv2.VideoCapture(fala); fps=cf.get(cv2.CAP_PROP_FPS); n=int(cf.get(cv2.CAP_PROP_FRAME_COUNT))
cp=cv2.VideoCapture(poco); pf=[]
while True:
    ok,f=cp.read()
    if not ok: break
    pf.append(f)
pfps=cp.get(cv2.CAP_PROP_FPS); pf=pf[:]
def fill(img,w=W,h=H):
    ih,iw=img.shape[:2]; s=max(w/iw,h/ih); img=cv2.resize(img,(int(iw*s+.5),int(ih*s+.5)),interpolation=cv2.INTER_LANCZOS4)
    y=(img.shape[0]-h)//2; x=(img.shape[1]-w)//2; return img[y:y+h,x:x+w]
pw,ph=int(W*ESC),int(H*ESC); px,py=W-pw,H-ph
ramp=np.ones((ph,pw),np.float32); fx=np.clip(np.arange(pw)/60,0,1); fy=np.clip(np.arange(ph)/60,0,1); ramp*=fx[None,:]; ramp*=fy[:,None]
import subprocess
ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-vf","unsharp=5:5:0.4:5:5:0.0","-c:v","libx264","-crf","10","-preset","slow","-pix_fmt","yuv444p",out],stdin=subprocess.PIPE)
prev=None; i=0
while True:
    ok,f=cf.read()
    if not ok: break
    r=seg.segment_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)),int(i*1000/fps))
    m=1-r.confidence_masks[0].numpy_view()
    m=np.clip((cv2.GaussianBlur(m,(0,0),2.0)-0.35)/0.3,0,1)
    if prev is not None: m=0.6*m+0.4*prev
    prev=m
    bg=fill(pf[min(int(i/n*len(pf)),len(pf)-1)])
    k=1.0; x0=0; y0=0   # zoom leve: jato em ~(72%,50%)
    bg=cv2.resize(bg[y0:y0+int(k*H),x0:x0+int(k*W)],(W,H),interpolation=cv2.INTER_LANCZOS4)
    fg=fill(f,pw,ph).astype(np.float32); mm=(fill(m.astype(np.float32),pw,ph)*ramp)[...,None]
    o=bg.astype(np.float32); roi=o[py:py+ph,px:px+pw]
    o[py:py+ph,px:px+pw]=fg*mm+roi*(1-mm)
    ff.stdin.write(o.astype(np.uint8).tobytes()); i+=1
ff.stdin.close(); ff.wait(); print(i,"frames",fps)
