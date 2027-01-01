from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
import re,os
s=open('icon.svg').read(); A='../android/app/src/main/res/'
def shot(pg,svg,n,out):
    pg.set_viewport_size({'width':n,'height':n}); pg.set_content(f'<style>*{{margin:0}}svg{{display:block;width:{n}px;height:{n}px}}</style>'+svg); pg.screenshot(path=out,omit_background=True)
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    shot(g,s,1024,'/tmp/i.png')
    fg=re.sub(r'<rect[^>]*/>','',s).replace('scale(0.86)','scale(0.6)')
    for k,n in dict(mdpi=108,hdpi=162,xhdpi=216,xxhdpi=324,xxxhdpi=432).items(): shot(g,fg,n,A+f'mipmap-{k}/ic_fg.png')
    b.close()
i=Image.open('/tmp/i.png').convert('RGBA')
i.convert('RGB').resize((192,192),1).save('../academy/icon-192.png'); i.convert('RGB').resize((512,512),1).save('../academy/icon-512.png')
m=Image.new('L',i.size,0);ImageDraw.Draw(m).rounded_rectangle([0,0,1023,1023],230,fill=255);r=i.copy();r.putalpha(m)
for k,n in dict(mdpi=48,hdpi=72,xhdpi=96,xxhdpi=144,xxxhdpi=192).items(): r.resize((n,n),1).save(A+f'mipmap-{k}/ic_launcher.png')
r.resize((512,512),1).save('/mnt/user-data/outputs/m/شعار_الأكاديمية.png')
os.makedirs(A+'mipmap-anydpi-v26',exist_ok=True)
open(A+'mipmap-anydpi-v26/ic_launcher.xml','w').write('<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android"><background android:drawable="@color/bg"/><foreground android:drawable="@mipmap/ic_fg"/></adaptive-icon>\n')
