"""Karelerden açık zeminli, 12 saniyelik tur videosu yapar. Kullanım: python 4_video.py KARELER"""
import sys,subprocess
from PIL import Image
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1080 -r 30 -i - -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -movflags +faststart Tur.mp4'.split(),stdin=subprocess.PIPE)
fr=[]
for i in range(180):
  o=Image.new('RGBA',(1440,1440),(244,239,236,255));o.alpha_composite(Image.open(f'{sys.argv[1]}/hd/{i:03}.webp'));fr.append(o.convert('RGB').resize((1080,1080),Image.LANCZOS).tobytes())
for f in fr*2:p.stdin.write(f)
p.stdin.close();sys.exit(p.wait())
