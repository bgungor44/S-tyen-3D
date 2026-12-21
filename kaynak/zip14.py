import zipfile,pathlib
d=pathlib.Path('../14-karsilastirma')
z=d.parent/'Pudra-3B-Karsilastirma.zip'
with zipfile.ZipFile(z,'w',8,compresslevel=3) as a:
 for f in d.iterdir():
  if f.suffix in ['.html','.glb','.txt','.jpg']:a.write(f,f.name)
with zipfile.ZipFile(z) as a:print(a.testzip(),a.namelist(),z.stat().st_size)
assert (d/'Pudra-II.glb').read_bytes()==(d.parent/'13-atolye/Pudra-II.glb').read_bytes()
