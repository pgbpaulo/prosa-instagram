import cv2,numpy as np
g=cv2.imread('canva/buffet-mesa-1080.png').astype(np.float32)
p=[(429,191),(600,190),(625,193),(665,193),(706,192),(722,187),(748,187),(800,194),(808,197),(818,250),(830,256),(833,300),(846,358),(853,361),(863,430),(875,434),(886,518),(893,524),(912,640),(916,650),(976,918),(972,966),(985,985),(990,990),(1018,1140),(1016,1155),(1022,1160),(1052,1298),(1046,1311),(468,1276),(448,1271),(-5,1250),(-5,1082),(76,946),(76,938),(166,752),(172,746),(236,612),(284,508),(290,500),(324,425),(330,416),(356,356),(400,262),(410,256),(410,226),(424,221)]
m=np.zeros(g.shape[:2],np.uint8); cv2.fillPoly(m,[np.int32(p)],255,cv2.LINE_AA)
gr=cv2.dilate(m,np.ones((7,7))).astype(np.float32)/255; fora=(1-gr)[...,None]
def bl(s):   # desfoca so com o que esta fora, sem halo branco das travessas
    n=cv2.GaussianBlur(g*fora,(0,0),s); d=cv2.GaussianBlur(fora[...,0],(0,0),s)[...,None]; return n/np.maximum(d,1e-3),d
A,da=bl(2.2); B,db=bl(5)
t=np.clip((np.arange(g.shape[0])-190)/260,0,1)[:,None,None]
o=B*(1-t)+A*t
M=cv2.GaussianBlur(m,(0,0),1.3).astype(np.float32)[...,None]/255
cv2.imwrite('canva/buffet-foco-1080.png',(g*M+o*(1-M)).clip(0,255).astype(np.uint8))
