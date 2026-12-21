const cp=require("child_process"),ff='./node_modules/@ffmpeg-installer/win32-x64/ffmpeg.exe'
let b=cp.execFileSync(ff,['-v','error','-i','../08-omni/omni.mp4','-vf','crop=768:720:256:0,scale=192:180,format=gray','-an','-f','rawvideo','-'],{maxBuffer:2e7})
let n=192*180,N=b.length/n,d=(i,j)=>{let s=0;for(let k=0;k<n;k++)s+=Math.abs(b[i*n+k]-b[j*n+k]);return s/n}
console.log(N,d(0,N-1))
for(let i=1;i<N;i++)if(d(i,i-1)>1)console.log(i,(i/24).toFixed(2),d(i,i-1).toFixed(1))
