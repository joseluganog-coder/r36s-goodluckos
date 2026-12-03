import argparse, pathlib, struct, shutil
p=argparse.ArgumentParser(); p.add_argument('base'); p.add_argument('boot'); p.add_argument('saida'); a=p.parse_args()
base,boot,out=map(pathlib.Path,(a.base,a.boot,a.saida)); offset=172032*512
if out.exists(): raise SystemExit('Saida ja existe; escolha outro nome.')
b=boot.read_bytes()
if b[:8]!=b'ANDROID!' or len(b)<2048: raise SystemExit('Boot invalido')
with base.open('rb') as f:
 f.seek(offset); h=f.read(2048)
if h[:8]!=b'ANDROID!': raise SystemExit('Base incompativel')
# Restrict replacement to original boot image footprint to avoid overwriting unknown regions.
def size(h):
 k,_,r,_,s,_,_,page=struct.unpack_from('<8I',h,8)
 if page!=2048: raise SystemExit('Page size inesperado')
 return page+sum((n+page-1)//page*page for n in (k,r,s))
if len(b)>size(h) or len(b)!=size(b): raise SystemExit('Novo boot excede espaco verificado ou tem formato inesperado; nao gravado.')
shutil.copyfile(base,out)
with out.open('r+b') as f:
 f.seek(offset); f.write(b)
print('Imagem criada:',out)
