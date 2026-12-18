// Montagens reduzidas para consulta, geradas depois das prévias.
const fs=require('node:fs'),os=require('node:os')
process.chdir(__dirname)
const {createCanvas,loadImage}=require(require.resolve('@napi-rs/canvas',{paths:[__dirname,os.homedir()+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node']}))
const seq=require('./build/tempos.json')
async function go(){
 for(const [i,s] of seq.entries()){
   const name=String(i+1).padStart(2,'0')
   const c=createCanvas(1452,Math.ceil(s.cues.length/2)*434),g=c.getContext('2d')
   g.fillStyle='#1b2b3d';g.fillRect(0,0,c.width,c.height)
   g.fillStyle='#ffffff';g.font='16px Helvetica'
   for(const [j,cue] of s.cues.entries()){
     const file=name+'-'+(j+1)
     const x=4+724*(j%2),y=434*Math.floor(j/2)
     g.fillText(file+'   /   '+(cue.end-.46).toFixed(1)+' s',x,y+20)
     g.drawImage(await loadImage('build/'+file+'.png'),x,y+24,720,405)
   }
   fs.writeFileSync('build/prancha-'+name+'.png',c.toBuffer('image/png'))
 }
}
go().catch(e=>{console.error(e);process.exit(1)})
