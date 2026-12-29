# Referenzfotos aus refs/<Ortsnummer>.jpg (0 Gedenkstein, 1 Kirchturm, 2 Museum, 3 Wachturm, 5 Bockhof, 6 Hauptstr.)
refs={}
for p in sorted(glob.glob('refs/*.jpg')):
    im=ImageOps.exif_transpose(Image.open(p)).convert('RGB'); im.thumbnail((640,640)); b=io.BytesIO(); im.save(b,'JPEG',quality=85)
    refs[p.split('/')[-1][:-4]]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
rjs='const REFS={'+','.join(f'{k}:"{v}"' for k,v in refs.items())+'};\n'+open('recog.js').read()
rep('\nhome();\n</script>','\n'+rjs+'home();\n</script>')
h=h.replace('</body>','<style>.sought{display:flex;align-items:center;gap:10px;margin:6px 0;color:var(--gold2)}.sought img{width:84px;height:84px;object-fit:cover;border-radius:10px;border:1px solid var(--line)}.meter{height:8px;border-radius:4px;background:#ffffff1a;overflow:hidden;margin:8px 0}.meter i{display:block;height:100%;width:0;background:linear-gradient(90deg,#b4232a,#d4af6a);transition:width .3s}</style>\n</body>',1)
print('Referenzen:',list(refs))
