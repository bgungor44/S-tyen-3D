from pathlib import Path
import zipfile
root=Path('../outputs/Sütyen 3D')
d=root/'12-model'
with zipfile.ZipFile(root/'Pudra-3B.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for p in [*d.glob('*.*'),*(root/'10-gelistirilmis/kare').glob('*.webp')]:
  z.write(p,p.relative_to(root))
 z.write('node_modules/three/LICENSE','12-model/Three-LICENSE.txt')
with zipfile.ZipFile(root/'Pudra-3B.zip') as z:
 assert z.testzip() is None
 print(len(z.namelist()),sum(n.endswith('.webp') for n in z.namelist()))
