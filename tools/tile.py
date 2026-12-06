import sys,glob,os
from PIL import Image
mode=sys.argv[1]
for d in sys.argv[2:]:
    fs=sorted(glob.glob(d+'/*.png'));
    if not fs: continue
    ims=[Image.open(f).convert('RGB') for f in fs]; W,H=ims[0].size
    per=8 if mode=='m' else 5 if mode=='t' else 4
    for s in range(0,len(ims),per):
        ch=ims[s:s+per]
        if mode in('m','t'):
            sheet=Image.new('RGB',(len(ch)*(W+10),H),(255,0,255))
            for i,im in enumerate(ch): sheet.paste(im,(i*(W+10),0))
            sc=min(1,2000/sheet.size[0])
        else:
            cols=2; rows=-(-len(ch)//cols); sheet=Image.new('RGB',(cols*(W+10),rows*(H+10)),(255,0,255))
            for i,im in enumerate(ch): sheet.paste(im,((i%cols)*(W+10),(i//cols)*(H+10)))
            sc=min(1,2000/sheet.size[0])
        sheet=sheet.resize((int(sheet.size[0]*sc),int(sheet.size[1]*sc)),Image.LANCZOS); o=d+'_%d.jpg'%(s//per); sheet.save(o,quality=78); print(o,sheet.size)
