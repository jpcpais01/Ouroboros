import sys
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage
im=Image.open(sys.argv[1]).convert('RGB')
a=np.asarray(im).astype(float)
lum=a.max(axis=2)
dark=lum<14
lab,n=ndimage.label(dark)
H,W=dark.shape
seeds=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1])
for (x,y) in [(400,350),(1000,350),(380,200),(1000,450)]: seeds.add(lab[y,x])
seeds.discard(0)
# keep only large components as background
sizes=ndimage.sum(dark,lab,range(n+1))
bgm=np.isin(lab,[s for s in seeds if sizes[s]>2000])
body=~bgm
m=Image.fromarray((body*255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
al=np.asarray(m).astype(float)/255
# soft blend on edges using luminance too
al=np.where(body, np.maximum(al, np.clip((lum-4)/12,0,1)*al.clip(0.5,1)), al)
rgba=np.dstack([a,al*255]).astype('uint8')
out=Image.fromarray(rgba,'RGBA'); out=out.crop(out.getbbox())
out.save(sys.argv[2]); print(out.size)
