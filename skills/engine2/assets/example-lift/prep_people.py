"""Skins of the downloaded people: TGA to JPG/PNG at sensible sizes, and a/people.json. usage: prep_people.py EXT"""
import glob,os,json
import cv2,numpy as np
import sys;E=sys.argv[1];R=E+'/Microsoft-Rocketbox/Assets/Avatars/';out={}
for g in sorted(glob.glob('a/p/*.glb')):
    n=os.path.basename(g)[:-4];d=glob.glob(R+f'*/{n}/Textures')[0];out[n]=[]
    for t in sorted(glob.glob(d+'/*.tga')):
        b=os.path.basename(t)[:-4];im=cv2.imread(t,cv2.IMREAD_UNCHANGED)
        if im is None:
            from PIL import Image;im=np.array(Image.open(t));im=im[...,[2,1,0,3]] if im.ndim==3 and im.shape[2]==4 else im[...,::-1] if im.ndim==3 else im
        kind=b.split('_')[-1];part='_'.join(b.split('_')[:-1])
        s=min(2048,im.shape[0])if kind in('color','normal') else 512
        im=cv2.resize(im,(s,s),interpolation=cv2.INTER_AREA)
        al=im.ndim==3 and im.shape[2]==4 and im[...,3].min()<250
        f=f'a/p/{b}.'+('png' if al else 'jpg');cv2.imwrite(f,im if al else (im[...,:3] if im.ndim==3 else im),[cv2.IMWRITE_JPEG_QUALITY,92])
        out[n].append([b,os.path.splitext(f)[1],s])
json.dump(out,open('a/people.json','w'))
for k,v in out.items():print(k,v)
