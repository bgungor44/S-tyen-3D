param([string]$ffmpeg="ffmpeg")
Set-Location $PSScriptRoot
$filters = '[0:v]split=10'+((0..9 | ForEach-Object {"[a$_]"}) -join '')+';'
foreach ($i in 0..9){
 $j=[Math]::Min($i,10-$i)
 $x=512*($j%3)
 $y=512*[Math]::Floor($j/3)
 $flip=if($i -gt 5){',hflip'}else{''}
 $filters+="[a$i]crop=512:512:$x`:$y$flip,trim=end_frame=12,setpts=PTS-STARTPTS[b$i];"
}
$filters+=((0..9|ForEach-Object {"[b$_]"}) -join '')+'concat=n=10:v=1:a=0[out]'
& $ffmpeg -hide_banner -loglevel error -y -framerate 24 -loop 1 -i ../02-denemeler/acilar.png -filter_complex $filters -map '[out]' -c:v libx264 -crf 14 -pix_fmt yuv420p -movflags +faststart pudra-test.mp4
