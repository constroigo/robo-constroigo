import sys, subprocess
from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/truetype/google-fonts/Poppins-'
f=lambda w,s: ImageFont.truetype(F+w+'.ttf',s)
W,H,FPS=1080,1920,30
NAVY=(15,34,64); YEL=(242,183,5); WHITE=(255,255,255); BLUE=(30,79,160)
def wrap(d,text,font,maxw):
    out=[];cur=''
    for w in text.split():
        t=(cur+' '+w).strip()
        if d.textbbox((0,0),t,font=font)[2]<=maxw: cur=t
        else: out.append(cur); cur=w
    out.append(cur); return out
def run(frase,autor,out,bg=NAVY,dur=10):
    n=len(frase); size=96 if n<40 else 82 if n<75 else 70
    fn=f('Bold',size); base=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(base)
    fg=NAVY if bg==YEL else WHITE; acc=BLUE if bg==YEL else YEL
    # marca fixa embaixo e selo em cima
    d.text((90,140),'constrói',font=f('Bold',66),fill=fg)
    bb=d.textbbox((90,140),'constrói',font=f('Bold',66)); d.rounded_rectangle((bb[2]+18,150,bb[2]+118,224),12,fill=acc); d.text((bb[2]+34,148),'GO',font=f('Bold',52),fill=bg)
    pb=d.textbbox((0,0),'FRASE DO DIA',font=f('Bold',36)); d.rounded_rectangle((90,270,90+pb[2]+44,270+pb[3]+26),14,fill=acc); d.text((112,278),'FRASE DO DIA',font=f('Bold',36),fill=bg)
    lines=wrap(d,frase,fn,900); lh=int(size*1.28); y0=820-len(lines)*lh//2
    words=[(li,w) for li,l in enumerate(lines) for w in l.split()]
    tw=0.6+len(words)*0.18; ta=tw+0.5
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
       '-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-shortest','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac',out],stdin=subprocess.PIPE)
    for k in range(int(dur*FPS)):
        t=k/FPS; im=base.copy(); dd=ImageDraw.Draw(im)
        a=min(1,t/0.4); qs=int(300*(0.6+0.4*a))
        dd.text((80,y0-330+int(40*(1-a))),'“',font=f('Bold',qs),fill=acc)
        nshow=int(max(0,(t-0.6)/0.18))+ (1 if t>=0.6 else 0)
        cnt=0
        for li,l in enumerate(lines):
            x=90; y=y0+li*lh
            for w in l.split():
                if cnt<nshow:
                    dd.text((x,y),w,font=fn,fill=fg)
                x+=dd.textbbox((0,0),w+' ',font=fn)[2]; cnt+=1
        if t>ta:
            al=min(1,(t-ta)/0.5); c=tuple(int(bg[i]+(acc[i]-bg[i])*al) for i in range(3))
            dd.text((90,y0+len(lines)*lh+50),'— '+autor,font=f('Medium',48),fill=c)
            dd.text((90,y0+len(lines)*lh+140),'Siga @constroigo e compartilhe 🔁'.replace(' 🔁',''),font=f('Medium',34),fill=c)
        p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
if __name__=='__main__':
    run(sys.argv[1],sys.argv[2],sys.argv[3],YEL if sys.argv[4:]==['y'] else NAVY)
