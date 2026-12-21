const fs=require('fs'),dir='../',d=dir+'09-karsilastirma/',data={}
for(let folder of ['rife','flow'])for(let name of fs.readdirSync(d+folder))data[folder+'/'+name]='data:image/webp;base64,'+fs.readFileSync(d+folder+'/'+name).toString('base64')
let text=fs.readFileSync(d+'index.html','utf8')
fs.writeFileSync(dir+'Pudra-RIFE-Flow.html',text.replace('<script>','<script>const embedded='+JSON.stringify(data)+';').replace('a.src=path','a.src=embedded[path]').replace('<a href="../index.html">Ürün sayfasına dön ↗</a>',''))
let page=fs.readFileSync(dir+'index.html','utf8')
if(!page.includes('09-karsilastirma/')) fs.writeFileSync(dir+'index.html',page.replace('▶ Omni karşılaştır</a>','Omni</a><a style="background:#492432;color:white;padding:9px 16px;border-radius:28px;text-decoration:none" href="09-karsilastirma/index.html">RIFE / Optical Flow ↗</a>'))
