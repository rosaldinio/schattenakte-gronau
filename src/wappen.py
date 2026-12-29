import collections
W=ImageOps.exif_transpose(Image.open(U+'de7c568a-image.png')).convert('RGBA')
px=W.load(); w,h_=W.size
q=collections.deque([(0,0),(w-1,0),(0,h_-1),(w-1,h_-1)]); seen=set(q)
while q:
    x,y=q.popleft(); r,g,b,a=px[x,y]
    if a and min(r,g,b)<200: continue
    px[x,y]=(r,g,b,0)
    for n in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
        if 0<=n[0]<w and 0<=n[1]<h_ and n not in seen: seen.add(n); q.append(n)
W=W.crop(W.getchannel('A').getbbox())
W.save('wappen.png')
b=io.BytesIO(); W.resize((360,round(360*W.height/W.width)),Image.LANCZOS).save(b,'PNG',optimize=True)
wappen='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
