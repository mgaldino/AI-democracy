// Todas as formas são desenhadas aqui. O relógio de cada cena segue a locução.
const fs=require('node:fs'),os=require('node:os'),{spawn}=require('node:child_process'),{once}=require('node:events')
process.chdir(__dirname)
const {createCanvas}=require(require.resolve('@napi-rs/canvas',{paths:[__dirname,os.homedir()+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node']}))
const seq=require('./build/tempos.json')
const duration=seq.at(-1).end, fps=24, W=1920,H=1080
const out='../../output/video/ia_mais_mercado_menos_poder'
const c=createCanvas(W,H),g=c.getContext('2d')
g.scale(W/1600,H/900)
const paper='#F9F6EE', navy='#1B2B3D', blue='#2763A3',red='#BA483B',gold='#DBA03E',deep='#966318',muted='#526170',line='#CBC8BB', pale='#E9E5D9',teal='#197767'
const clamp=x=>Math.min(1,Math.max(0,x))
const ease=x=>{x=clamp(x);return x*x*(3-2*x)}
const lerp=(x,y,t)=>x+(y-x)*t
const mix=(a,b,t)=>{
 if(t===0)return a;if(t===1)return b
 return 'rgb('+[1,3,5].map(i=>Math.round(lerp(parseInt(a.slice(i,i+2),16),parseInt(b.slice(i,i+2),16),t))).join(',')+')'
}
const fade=(a,fn)=>{if(a<=0)return;g.save();g.globalAlpha*=clamp(a);fn();g.restore()}
const at=(x,y,k,fn)=>{g.save();g.translate(x,y);g.scale(k,k);fn();g.restore()}
const text=(s,x,y,size,color=navy,bold=false,align='left',serif=false)=>{
 g.font=(bold?'bold ':'')+size+'px '+(serif?'"Georgia","Palatino",serif':'"Avenir Next","Helvetica Neue",sans-serif')
 g.fillStyle=color;g.textAlign=align;g.textBaseline='alphabetic';g.fillText(s,x,y)
}
const mid=(s,x,y,size,col=navy,b=false,serif=false)=>text(s,x,y,size,col,b,'center',serif)
const title=(s,x,y,size=70,col=navy)=>text(s,x,y,size,col,false,'left',true)
function disc(x,y,r,color){
 if(r<=0)return
 g.beginPath();g.arc(x,y,r,0,Math.PI*2);g.fillStyle=color;g.fill()
}
function box(x,y,w,h,fill,stroke='',r=0,l=3){
 g.beginPath();g.roundRect(x,y,w,h,r)
 if(fill){g.fillStyle=fill;g.fill()}
 if(stroke){g.strokeStyle=stroke;g.lineWidth=l;g.stroke()}
}
function path(points,col=navy,w=3,fill=''){
 g.beginPath();points.forEach(([x,y],i)=>i?g.lineTo(x,y):g.moveTo(x,y))
 if(fill){g.fillStyle=fill;g.fill()}
 if(w>0){g.strokeStyle=col;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke()}
}
const hline=(x,y,end,col=line,w=2)=>path([[x,y],[end,y]],col,w)
const arrow=(x,y,xx,yy,col=navy,w=4,len=16)=>{
 path([[x,y],[xx,yy]],col,w)
 const a=Math.atan2(yy-y,xx-x)
 path([[xx-len*Math.cos(a-.58),yy-len*Math.sin(a-.58)],[xx,yy],[xx-len*Math.cos(a+.58),yy-len*Math.sin(a+.58)]],col,w)
}
function factory(x,y,k,col,t){
 at(x,y,k,()=>{
   box(-122,-117,28,106,paper,col,1,5)
   path([[-135,90],[-135,-15],[-51,-67],[-51,-15],[38,-67],[38,-15],[126,-67],[126,90],[-135,90]],col,5,paper)
   for(let i=0;i<6;i++)box(-111+39*i,3,22,20,col)
   box(-34,48,64,42,paper,col,1,4)
   hline(-160,92,153,col,5)
   for(let j=0;j<3;j++){
     let p=(t*.26+j/3)%1
     fade((1-p)*.42,()=>disc(-108+p*45,-138-p*65,8+p*13,col))
   }
 })
}
function chip(x,y,k,col,t){
 at(x,y,k,()=>{
  for(let i=-2;i<3;i++){
   for(let j of [-1,1]){
     hline(j*81,i*29,j*107,col,5)
     path([[i*29,j*81],[i*29,j*107]],col,5)
   }
  }
  box(-82,-82,164,164,paper,col,15,6)
  box(-60,-60,120,120,paper,col,7,3)
  for(let i=-1;i<=1;i++)for(let j=-1;j<=1;j++)disc(i*31,j*31,6+1.8*Math.sin(t*3+i+j),col)
 })
}
function cloud(x,y,k,t){
 at(x,y,k,()=>{
  for(let i=0;i<3;i++){
    box(-119,-100+i*70,238,57,paper,blue,8,5)
    for(let j=0;j<5;j++)hline(-95+j*18,-72+i*70,-89+j*18,blue,6)
    disc(84,-72+i*70,7,Math.sin(2*t+i)>0?blue:gold)
  }
 })
}
function stream(x,y,xx,yy,t,col,progress=1){
 const ex=lerp(x,xx,progress),ey=lerp(y,yy,progress)
 if(progress<.02)return
 arrow(x,y,ex,ey,col,3.5)
 for(let i=0;i<4;i++){
   let z=(t*.26+i*.25)%1
   if(z<progress-.015){disc(lerp(x,xx,z),lerp(y,yy,z),10,paper);disc(lerp(x,xx,z),lerp(y,yy,z),7,col)}
 }
}
function cross(x,y,k=1){
 at(x,y,k,()=>{
 disc(0,0,41,paper)
 path([[-18,-18],[18,18]],red,9);path([[18,-18],[-18,18]],red,9)
 })
}
function legend(x,y,labels){
 for (const [s,col] of labels){
  disc(x+9,y-9,9,col);text(s,x+32,y,27,navy)
  x+=g.measureText(s).width+85
 }
}
function dots(x,y,step,f){
 for(let i=0;i<1000;i++){
   const a=Math.floor(i/20),b=i%20
   const [col,dy=0,size=1,dx=0]=f(i,a,b)
   disc(x+a*step+dx,y+b*step+dy,step*.338*size,col)
 }
}
function draw(t){
 const idx=Math.max(0,seq.findLastIndex(s=>s.start<=t)),s=seq[idx],local=t-s.start
 const r=(delay=0,d=1)=>ease((local-delay)/d)
 const q=(i,delay=0,d=1)=>ease((t-s.cues[i].start-delay)/d)
 const label=['O PARADOXO','A DECISÃO DE INVESTIR','A AMEAÇA','PESOS FECHADOS','PESOS ABERTOS','O RESULTADO','OS INTERESSES','A LIÇÃO'][idx]
 g.fillStyle=paper;g.fillRect(0,0,1600,900)
 const start=idx===0?1:r(0,.49),end=idx===7?1:ease((s.end-t)/.41)
 fade(start*end,()=>{
  g.translate(0,(1-start)*12)
  text(label,90,78,24,muted,true)
  if([3,5,6].includes(idx))text('Exemplo hipotético',1510,78,25,muted,false,'right')
  if(idx===0){
   title('E se a China ajudasse',90,191,78)
   title('os EUA a vender mais?',90,283,78)
   const rise=q(0,1.9,3.65)
   dots(104,399,19,(i,a,b)=>{
     const show=ease((local-.021*a-.012*b)/.92)
     const shift=ease((rise*1.6-a/80-b/120)/.75)
     return [i<400?blue:i<560?mix(red,blue,shift):red,50*(1-show)-Math.sin(shift*Math.PI)*19,show]
   })
   fade(r(2.8,1),()=>{
    mid('Mercado dos EUA',1280,449,39,blue,true)
    arrow(1280,565,1280,489,blue,8,23)
   })
   fade(q(1,.1),()=>{
    mid('Influência dos EUA',1280,642,39,blue,true)
    arrow(1280,675,1280,751,blue,8,23)
   })
   legend(94,822,[['Tecnologia americana',blue],['Tecnologia chinesa',red]])
  } else if(idx===1){
   title('A escolha de uma fábrica brasileira',90,182,68)
   const u=q(0,1),v=q(1),a=q(2,1.8),b=q(3,.2,2)
   factory(1230,450,1.15,navy,t)
   mid('Fábrica no Brasil',1230,647,37,navy,true)
   fade(u,()=>{
     cloud(335,431,1.1,t)
     mid('Serviço americano',335,647,37,blue,true)
     stream(515,438,1012,438,t,blue,q(0,2.3,1.15))
   })
   fade(v,()=>{
    mid('Máquinas e treinamento',1230,702,30,muted)
    hline(1039,720,1421,gold,4)
   })
   fade(a,()=>{
    box(701,397,121,83,paper)
    mid('?',762,475,102,deep,true,true)
    mid('E depois da eleição?',762,334,36,deep,true)
   })
   fade(b,()=>{
    mid('O serviço pode depender do apoio do Brasil.',800,806,42,navy,false,true)
   })
  } else if(idx===2){
   const u=q(1,.12),v=q(2,0,2.5),w=q(3,1.6)
   title('Quanto custa interromper o serviço?',90,182,66)
   const y=435
   factory(1180,y,1,navy,t)
   mid('Brasil',1180,y+160,36,navy,true)
   mid('Perda de produção',1180,y+218,34,red)
   fade(u,()=>{
    cloud(386,y,1,t)
    mid('Estados Unidos',386,y+160,36,navy,true)
    mid('Perda de receita',386,y+218,34,red)
    hline(565,y,974,line,5);cross(771,y)
    for(let i=0;i<26;i++){
      const appear=ease((v-i/28)*9)
      disc(577+(i%13)*32,y+79+Math.floor(i/13)*29,9*(i<6?1:appear),blue)
    }
   })
   fade(w,()=>{
    hline(90,686,1510)
    mid('E se Washington voltar atrás?',800,748,39,navy,false,true)
    mid('O governo paga um custo político em casa.',800,800,32,deep,true)
   })
  } else if(idx===3){
   title('O risco afasta compradores',90,180)
   const u=q(2,1,2.8),v=q(3,1.1,2.8), z=q(1,.1)
   dots(105,303,20,(i,a,b)=>{
    const arrive=ease((local-a*.046-b*.042)/1.4)
    const ux=ease((u*1.5-a*.009-b*.007)/.9)
    const vx=ease((v*1.5-(31-a)*.031-b*.008)/.95)
    const lost=i>=400&&i<628
    const col=mix(line,i<628?blue:red,ux)
    return [lost?mix(col,red,vx):col,(1-arrive)*53-(lost?Math.sin(vx*Math.PI)*10:0),arrive]
   })
   fade(z*(1-q(2,0,.6)),()=>{
    mid('1.000',1315,471,92,navy,false,true)
    mid('compradores',1315,530,32,navy)
   })
   fade(q(2,.6),()=>{
    mid('Fatia americana',1315,317,32,blue,true)
    mid('62,8%',1315,433,84,mix(blue,muted,v),false,true)
    mid('com garantia',1315,480,29,muted)
    fade(v,()=>{
     mid('40%',1315,608,96,blue,false,true)
     mid('com risco de corte',1315,658,29,blue,true)
    })
   })
   fade(q(2,.4),()=>legend(92,785,[['Tecnologia americana',blue],['Tecnologia chinesa',red]]))
  } else if(idx===4){
   title('Uma cópia que fica no Brasil',90,181)
   const u=q(1,0,3),v=q(2,.5),w=q(3,.2)
   cloud(288,338,.66,t)
   mid('Serviço americano',288,465,30,blue,true)
   chip(288,623,.61,red,t)
   mid('Modelo chinês',288,752,30,red,true)
   factory(1190,480,1.1,navy,t)
   mid('Fábrica no Brasil',1190,672,35,navy,true)
   fade(1-v,()=>stream(399,338,967,338,t,blue))
   fade(v,()=>{hline(399,338,967,line,4);cross(688,338)})
   fade(1-q(1,4),()=>stream(399,621,912,621,t,red,u))
   fade(u,()=>chip(956,621,.45,red,t))
   fade(q(1,2.5),()=>{mid('Cópia local',904,738,30,red,true);stream(955,547,1040,482,t,red)})
   fade(w,()=>mid('Menos a perder se houver um corte.',800,825,42,teal,false,true))
  } else if(idx===5){
   const a=q(1,.2),b=q(1,2.6,3),d=q(2,.2,3.3),e=q(3,.1,2),f=q(4,.75,1.8)
   fade(1-a,()=>title('A exigência perde força',90,179))
   fade(a,()=>title('O seguro supera a concorrência',90,179,66))
   const p=q(0,.55)
   fade(1-a,()=>{
     text('Risco de corte',106,360,43,navy,true)
     mid('45,6%',435,565,124,red,false,true)
     arrow(697,526,873,526,navy,5,25)
     fade(p,()=>mid('0%',1155,565,124,teal,false,true))
     mid('Pesos fechados',435,661,38,muted)
     fade(p,()=>mid('Pesos abertos',1155,661,38,muted))
   })
   fade(a,()=>{
     dots(104,298,20,(i,x,y)=>{
      const competition=ease((b*1.5-(31-x)*.06-y*.013)/1.02)
      const gain=ease((e*1.65-(x-20)*.055-y*.011)/.98)
      let col=i<400?blue:red
      if(i>=400&&i<560)col=mix(mix(blue,gold,d),blue,gain)
      if(i>=560&&i<628)col=mix(blue,red,competition)
      return [col,i>=400&&i<560?-Math.sin(Math.PI*gain)*12:0]
     })
     mid('Com garantia',1310,298,30,muted,true)
     mid('62,8%',1206,368,48,navy,false,true)
     arrow(1297,350,1351,350,navy,4,14)
     mid('56%',1428,368,48,navy,false,true)
     fade(d,()=>{
      hline(1148,427,1472)
      mid('Com a decisão',1310,494,30,blue,true)
      mid('de Washington',1310,533,30,blue,true)
      mid('40%',1206,624,53,blue,false,true)
      arrow(1297,606,1351,606,blue,4,14)
      mid('56%',1428,624,53,blue,false,true)
     })
     fade(1-d,()=>legend(92,776,[['Tecnologia americana',blue],['Tecnologia chinesa',red]]))
     fade(d*(1-e),()=>legend(92,776,[['Clientes recuperados graças ao seguro',gold]]))
     fade(e*(1-f),()=>text('+16 pontos percentuais para os EUA',90,782,43,blue,true))
     fade(f,()=>{
      text('Alinhamento adicional esperado',90,782,40,teal,true)
      mid('0,24',934,782,50,teal,false,true)
      arrow(1018,765,1082,765,teal,4,14)
      mid('0',1141,782,50,teal,false,true)
     })
   })
  } else if(idx===6){
   title('Quem ganha com a abertura?',90,179,69)
   const scenario=q(2,.65),gain=q(3,2.5,1.15)
   text('Ganho líquido de abrir, em unidades do modelo',93,260,32,muted)
   const cols=[{x:851,label:'1,50',o:q(0,.1)},{x:1290,label:'1,80',o:scenario}]
   text('Valor médio do apoio',94,342,32,muted,true)
   text('para Washington',94,385,32,muted,true)
   const rows=[['Pequim',red],['Washington',blue],['Empresas americanas',navy]]
   const values=[['+0,0240','+0,0432','+0,3424'],['+0,0240','−0,0288','+0,3424']]
   for(let k=0;k<2;k++){
    const {x,label,o}=cols[k]
    fade(o,()=>{
      mid(label,x,373,54,navy,true)
    })
   }
   for(let n=0;n<3;n++){
    const y=486+n*117
    const p=n===0?q(0,.6):n===1?q(1,.5):q(1,3.65)
    fade(p,()=>{
     hline(92,y-57,1510)
     disc(109,y-3,9,rows[n][1]);text(rows[n][0],146,y+10,37,navy,true)
     for(let k=0;k<2;k++){
       const z=k===0?1:n===0?q(2,2):n===1?gain:q(3,0)
       fade(z,()=>mid(values[k][n],cols[k].x,y+15+(1-z)*14,54,k===1&&n===1?red:teal,false,true))
     }
    })
   }
   fade(gain,()=>{hline(1162,634,1418,red,4);text('Só Pequim decide publicar.',90,824,32,muted)})
  } else {
   title('Mais mercado, menos poder?',90,182,73)
   const a=q(1,.1),b=q(2,.05),d=q(2,3.9)
   cloud(326,434,1,t)
   factory(1250,443,1,navy,t)
   mid('Fornecedor',326,626,38,navy,true)
   mid('Compradores',1250,626,38,navy,true)
   fade(1-b,()=>stream(502,420,1041,420,t,blue))
   fade(a,()=>{
     for(let i=0;i<24;i++)disc(575+36*(i%12),494+34*Math.floor(i/12),9*ease((a-i*.024)*2.6),blue)
   })
   fade(b,()=>{
     hline(502,420,1041,line,4);cross(774,420)
     mid('Quanto perderiam?',1250,710,44,red,false,true)
   })
   fade(d,()=>mid('Quanto perderia?',326,710,44,blue,false,true))
   text('Modelo teórico de Manoel Galdino',90,825,26,muted)
  }
 })
 const gap=8
 for(const z of seq){
   const x=90+1420*z.start/duration,y=90+1420*z.end/duration-gap
   hline(x,862,y,line,4)
   if(t>z.start)hline(x,862,lerp(x,y,clamp((t-z.start)/(z.end-z.start))),blue,5)
 }
}
async function render(){
 if(process.argv.includes('--preview')){
   for(const n of [4,11,20,33,50,56,66,75,84,95,105,113,122,128,133,139,154,169,177,191]){
     draw(n);fs.writeFileSync('build/t'+n+'.png',c.toBuffer('image/png'))
   }
   return
 }
 const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size',W+'x'+H,'-framerate',String(fps),'-i','pipe:0','-f','s16le','-ar','24000','-ac','1','-i','build/voz.pcm','-i',out+'.srt','-map','0:v','-map','1:a','-map','2:s','-c:v','libx264','-threads','6','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','112k','-ar','48000','-c:s','mov_text','-metadata:s:s:0','language=por','-metadata:s:a:0','language=por','-metadata','title=Mais mercado, menos poder?','-movflags','+faststart',out+'.mp4'],{stdio:['pipe','inherit','inherit']})
 const finished=once(ff,'close')
 for(let n=0;n<Math.ceil(fps*duration);n++){
   draw(n/fps)
   if(!ff.stdin.write(c.data()))await once(ff.stdin,'drain')
   if(n%(fps*20)===0)console.log('Renderizado até',n/fps,new Date().toISOString())
 }
 ff.stdin.end()
 const [code]=await finished
 if(code!==0)throw Error('ffmpeg retornou '+code)
}
render().catch(e=>{console.error(e);process.exit(1)})
