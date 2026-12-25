import os, numpy as np, cv2
from PIL import Image
for n in os.listdir('mine'):
    src = Image.open('mine/' + n); ai = Image.open('x4/' + n).convert('RGB')
    W, H = src.width * 2, src.height * 2
    a = np.asarray(ai.resize((W, H), Image.LANCZOS)).astype(np.float32)
    s = np.asarray(src.convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32)
    hs = s - cv2.GaussianBlur(s, (0, 0), 2.0); ha = a - cv2.GaussianBlur(a, (0, 0), 2.0)
    o = cv2.GaussianBlur(a, (0, 0), 2.0) + np.where(np.abs(hs) > np.abs(ha), hs, ha) * 1.1
    out = Image.fromarray(np.clip(o, 0, 255).astype(np.uint8))
    if src.mode == 'RGBA': out.putalpha(src.getchannel('A').resize((W, H), Image.BICUBIC))
    out.save('out/' + n)
