import sys,glob; sys.path.insert(0,'prosa-instagram')
from marca.estilo import *; from PIL import Image,ImageDraw,ImageOps,ImageFilter,ImageEnhance
import pillow_heif; pillow_heif.register_heif_opener()
def faz(n,crop,r,out,Y=1450):
    a=azulejo(1080,1920,'vinho'); im=ImageOps.exif_transpose(Image.open(glob.glob(f'a/{n}.*')[0])).convert('RGB'); w,h=im.size
    im=im.crop((int(crop[0]*w),int(crop[1]*h),int(crop[2]*w),int(crop[3]*h))); im=ImageOps.fit(im,(1080+200,Y+200),Image.LANCZOS).filter(ImageFilter.GaussianBlur(r)).crop((100,100,1180,Y+100))
    im=ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(1.35)).enhance(.86); R_,G_,B_=im.split(); im=Image.merge('RGB',(R_.point(lambda v:min(255,int(v*1.05))),G_,B_.point(lambda v:int(v*.72)))); a.paste(im,(0,0)); ImageDraw.Draw(a).rectangle((0,Y-6,1080,Y+6),fill=CREME)
    y=texto(a,'Tá vendo',455,960,CREME,x=60,alt=190); y=texto(a,'embaçado?',y+50,960,CREME,x=60)
    texto(a,'É fome.',Y+68,520,MEL,x=60); z=texto(a,'Almoço a partir das 11h',Y+262,470,CREME,x=60); texto(a,'no Prosa Mineira',z+26,470,CREME,x=60,alt=42); logo(a,Y+110,300,x=720); print(y); salvar(a,out); return a
faz(44,(0,.0,1,1),14,'fome-story.jpg')
