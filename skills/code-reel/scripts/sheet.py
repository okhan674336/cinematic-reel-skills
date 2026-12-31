"""Contact sheet of the rendered frames, plus the first and last frame for the loop check. usage: sheet.py [step] [columns]"""
import cv2,numpy as np,glob,sys
F=sorted(glob.glob('fr/*.jpg'));st=int(sys.argv[1]) if len(sys.argv)>1 else 38;n=int(sys.argv[2]) if len(sys.argv)>2 else 12
S=[cv2.resize(cv2.imread(f),(216,384),interpolation=cv2.INTER_AREA) for f in F[::st]+[F[0],F[-1]]]
while len(S)%n:S.append(S[0]*0)
cv2.imwrite('sheet.jpg',np.vstack([np.hstack(S[i:i+n]) for i in range(0,len(S),n)]));print(len(F),'frames -> sheet.jpg')
