// Todas as formas são desenhadas aqui. O relógio de cada cena segue a locução.
const fs=require('node:fs'),os=require('node:os'),{spawn}=require('node:child_process'),{once}=require('node:events')
process.chdir(__dirname)
const {createCanvas}=require(require.resolve('@napi-rs/canvas',{paths:[__dirname,os.homedir()+'/.cache/codex-runtimes/codex-primary-runtime/dependencies/node']}))
const seq=require('./build/tempos.json')
const duration=seq.at(-1).end, fps=24, W=1920,H=1080
const out='../../output/video/ia_difusao_dora_legendado'
const captions=require('./build/legendas.json')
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
const right=(s,x,y,size,col=navy,b=false)=>text(s,x,y,size,col,b,'right')
const num=(s,x,y,size,col=navy)=>mid(s,x,y,size,col,false,true)
const A=deep,B=teal
function sheet(x,y,k,col,done=0){
 at(x,y,k,()=>{
  path([[-84,107],[-84,-107],[33,-107],[84,-56],[84,107],[-84,107]],col,5,paper)
  path([[33,-107],[33,-56],[84,-56]],col,5)
  for(let i=0;i<4;i++)hline(-59,-28+23*i,i===3?8:54,col,5)
  fade(done,()=>{disc(62,76,46,teal);path([[42,78],[56,92],[83,60]],paper,8)})
 })
}
function globe(x,y,k,col,t){
 at(x,y,k,()=>{
  disc(0,0,105,paper)
  const oval=(x,y,a,b)=>{g.beginPath();g.ellipse(x,y,a,b,0,0,Math.PI*2);g.strokeStyle=col;g.lineWidth=4;g.stroke()}
  oval(0,0,105,105)
  hline(-105,0,105,col,4);for(let i of [-1,1])hline(-89,54*i,89,col,4)
  for(let i=0;i<3;i++)oval(0,0,Math.abs(104*Math.sin(t*.14+i*Math.PI/3)),105)
 })
}
function marks(x,y,p,color,size=22){
 for(let i=0;i<100;i++){
   let row=Math.floor(i/10),col=i%10
   disc(x+size*col,y+size*row,size*.37,i<Math.round(56*p)?color:line)
 }
}
function boat(x,y,k,t){
 at(x,y,k,()=>{
   path([[-126,0],[123,0],[82,40],[-94,40],[-126,0]],navy,4,pale)
   for(let i=-2;i<=2;i++)box(i*39-17,-35,34,29,i%2?teal:gold)
   path([[-89,-39],[-89,-83],[-46,-83],[-46,-39]],navy,5)
   for(let i=0;i<2;i++){
    const pts=Array.from({length:101},(_,j)=>[3*j-150,55+17*i+4*Math.sin(t*2+j*.4)])
    path(pts,blue,4)
   }
 })
}
function draw(t){
 const idx=Math.max(0,seq.findLastIndex(z=>z.start<=t)),s=seq[idx],local=t-s.start
 const q=(i,delay=.2,d=1)=>ease((t-s.cues[i].start-delay)/d)
 const label=['A DIFUSÃO DA INTELIGÊNCIA ARTIFICIAL','A ESCOLHA DO FORNECEDOR','OS PESOS ABERTOS','O VALOR POLÍTICO','O RISCO DE SUSPENSÃO','OS DOIS MERCADOS','UMA COMPARAÇÃO','O RESULTADO MUNDIAL','A DECISÃO DE FINANCIAR','O QUE OBSERVAR'][idx]
 g.fillStyle=paper;g.fillRect(0,0,1600,900)
 const appear=idx?ease(local/.48):1
 fade(appear*(idx===9?1:ease((s.end-t)/.4)),()=>{
  g.translate(0,(1-appear)*10)
  text(label,90,78,24,muted,true)
  right(idx===9?'Manoel Galdino  ·  USP':idx>=5?'Tabela 2   /   Exemplo hipotético':idx===0?'Manoel Galdino   /   Exemplo hipotético':'Exemplo hipotético',1510,78,25,muted)
  hline(90,105,1510)
  const header=(str,size=65)=>title(str,90,199,size)
  if(idx===0){
   header('Uma abertura, dois efeitos opostos',68)
   mid('Empresas que escolhem o serviço americano',800,282,34,muted)
   for(const [i,col,x] of [[0,A,442],[1,B,1158]]){
     let p=q(1,2.7,3.25),v=q(4+i,i?.93:1.55,1.15)
     fade(q(0,.2+i*.35),()=>{
      mid('País '+(i?'B':'A'),x,367,41,col,true)
      marks(x-191,428,p,blue)
      fade(q(2,0,.65),()=>num('56%',x+120,553,85,blue))
      fade(v,()=>{
       const y=i?740:697
       arrow(x-110,y,x-110,y+(i?-1:1)*43*v,col,6,18)
       mid(i?'Ganho':'Perda',x+25,733,39,col,true)
      })
     })
   }
   path([[800,320],[800,742]],line,2)
  } else if(idx===1){
   header('Uma seguradora brasileira')
   sheet(1230,450,1.05,navy,q(1,1))
   mid('Pedidos de indenização',1230,649,35,navy,true)
   fade(q(0,1),()=>mid('Análise com IA',1230,704,31,muted))
   fade(q(1),()=>{
     cloud(333,450,1.05,t)
     mid('Serviço americano',333,649,35,blue,true)
     fade(q(2,.5),()=>mid('Meses para integrar',333,704,31,muted))
     const z=q(3,.9,.8)
     fade(1-z,()=>stream(511,450,1050,450,t,blue,q(2,.1,2)))
     fade(z,()=>{hline(511,450,1050,line,5);cross(780,450);mid('E se faltar acesso?',780,358,38,red,true)})
   })
  } else if(idx===2){
   header('A cópia chinesa pode servir de reserva',61)
   const sent=q(1,.1,2.2),usa=q(2,.25),cut=q(3,.5),sign=q(4,.6)
   chip(295,558,.77,red,t)
   mid('Modelo chinês',295,695,32,red,true)
   fade(1-sent,()=>mid('Publicação dos pesos',295,373,31,muted))
   sheet(1290,461,.93,navy,sign)
   mid('Seguradora',1290,650,35,navy,true)
   fade(1-usa,()=>stream(431,569,944,569,t,red,sent))
   fade(sent,()=>{
    chip(978,570,.55,red,t);mid('Cópia local',978,695,32,red,true)
    stream(1056,568,1164,493,t,red,Math.max(1-usa,cut-sign))
   })
   fade(usa,()=>{
    cloud(295,322,.73,t)
    mid('Serviço americano',295,440,32,blue,true)
    fade(1-cut+sign,()=>stream(431,322,1167,322,t,blue,q(2,.6,1.3)))
    fade(cut-sign,()=>{hline(431,322,1167,line,4);cross(795,322)})
    fade(sign,()=>mid('Contrato assinado',795,422,34,teal,true))
   })
  } else if(idx===3){
   header('Quanto vale uma concessão adicional?',62)
   fade(q(1),()=>mid('Mesmos preços, tecnologia e perfil de compradores',800,277,33,muted))
   for(const [i,col,x] of [[0,A,444],[1,B,1156]]){
    fade(q(0,.2+i),()=>{
      mid('País '+(i?'B':'A'),x,365,42,col,true)
      fade(1-q(3),()=>globe(x,516,.98,col,t))
      fade(q(3),()=>boat(x,500+2*Math.sin(t*2),1.15,t))
      fade(q(2,.5+i*.55),()=>mid(i?'Valor intermediário':'Valor baixo',x,650,36,col,true))
      fade(q(4+i),()=>mid(i?'A pressão pode mudar a decisão.':'Já negaria acesso ao porto.',x,710,31,navy))
    })
   }
   path([[800,320],[800,728]],line,2)
  } else if(idx===4){
   header('A política vem depois do contrato',65)
   const xx=[185,545,915,1345]
   const steps=[['Contrato','A empresa escolhe'],['Eleição','Muda o governo?'],['Exigência','Prova de apoio'],['Se houver falha','Corte ou exceção']]
   const prog=[q(0),q(0,2.35),q(1,.9),q(2,.2)]
   for(let i=0;i<4;i++){
    const x=xx[i],cc=i===3?red:blue
    fade(prog[i],()=>{
     if(i)arrow(xx[i-1]+60,394,lerp(xx[i-1]+62,x-66,prog[i]),394,muted,3,13)
     disc(x,394,41,cc);mid(String(i+1),x,410,43,paper,true)
     mid(steps[i][0],x,306,37,navy,true);mid(steps[i][1],x,497,29,muted)
    })
   }
   fade(q(3),()=>{
    hline(90,556,1510)
    mid('Corte',455,621,33,red,true);mid('Perda de vendas',455,675,35,navy)
    fade(q(3,1.95),()=>{mid('Exceção',1145,621,33,teal,true);mid('Custo político interno',1145,675,35,navy)})
   })
   fade(q(4),()=>{mid('A empresa antecipa o risco',770,253,30,deep,true);arrow(1200,246,1000,246,deep,4);arrow(540,246,240,246,deep,4)})
  } else if(idx===5||idx===6){
   header(idx===5?'Quem escolhe o serviço americano?':'E se a exigência continuasse em B?',65)
   const fixed=idx===6
   const a0=fixed?1:q(1,.3),b0=fixed?1:q(3,.4)
   const a=fixed?q(2,0,2.1):q(2,.6,2.8),b=fixed?q(4,.1,2.2):q(6,.1,2.6)
   const x0=430,x1=1150,yy=n=>630-11*(n-40)
   mid('Pesos fechados',x0,280,33,muted,true)
   mid('Pesos abertos',x1,280,33,muted,true)
   for(const x of [x0,x1])path([[x,323],[x,663]],line,2)
   for(const [i,col,p,u,v,f,z] of [[0,A,a0,a,62.8,56,'62,8%'],[1,B,b0,b,40,fixed?43.64:56,'40%']]){
    fade(p,()=>{
     const top=yy(v),end=yy(f)
     disc(x0,top,13,col)
     right((i?'B    ':'A    ')+z,x0-39,top+15,43,col,true)
     path([[x0,top],[lerp(x0,x1,u),lerp(top,end,u)]],col,7)
     disc(lerp(x0,x1,u),lerp(top,end,u),12,col)
     fade(ease((u-.7)/.3),()=>{
      if(!i||fixed)text(i?'43,64%':'56%',x1+38,end+21,64,fixed?col:blue,false,'left',true)
      mid(i?(fixed?'+3,64 pontos':'+16 pontos'):'−6,8 pontos',790,i?lerp(top,end,.5)+58:lerp(top,end,.5)-32,33,col,true)
     })
    })
   }
   const notes=fixed?['Com a abertura já garantida','A sem exigência   •   B com exigência','Em A, os EUA perdem clientes para o modelo chinês.','Em B, a reserva reduz a perda se houver um corte.','Em B, os EUA ganham clientes mesmo com a exigência.','O ganho em B não cobre a perda em A.']:['Parcela das empresas que escolhem os EUA para a mesma tarefa','A já tinha acesso seguro.','A alternativa chinesa atrai compradores.','Em B, o risco de corte era de 45,6%.','Com a reserva, B oferece menos em troca do acesso.','Washington desiste da exigência em B.','O risco de corte em B cai a zero.']
   for(let i=0;i<notes.length;i++)fade(q(i,.1,.65)*(i===notes.length-1?1:1-q(i+1,0,.42)),()=>mid(notes[i],800,735,33,navy))
  } else if(idx===7){
   header('Como muda a fatia americana no mundo?',61)
   const x=[710,1040,1370],row=[423,536,672]
   const cells=[['Pesos fechados','Referência','62,8%','40%','51,40%'],['Pesos abertos','Exigência em B','56%','43,64%','49,82%'],['Pesos abertos','Sem exigência','56%','56%','56%']]
   text('Mercado',90,333,33,navy,true)
   text('Peso',365,333,33,navy,true)
   for(let i=0;i<3;i++){
    const col=[A,B,blue][i]
    hline(90,row[i]-70,1510)
    text(['País A','País B','Mundo'][i],90,row[i],39,col,true)
    text(['50%','50%','100%'][i],365,row[i],34,muted)
    for(let j=0;j<3;j++){
      const data=cells[j]
      const p=j===0?q(1,i*.6):j===1?q(2,i*.65):i===2?q(4,.45):q(3,i*.75)
      if(i===0)fade(p,()=>{mid(data[0],x[j],291,30,navy,true);mid(data[1],x[j],335,29,muted)})
      fade(p,()=>{
       const color=i===2?[blue,red,teal][j]:col
       num(data[2+i],x[j],row[i]+(1-p)*18,i===2?59:50,color)
       if(i===2&&j>0)mid(j===1?'−1,58 ponto':'+4,6 pontos',x[j],731,31,color,true)
       if(i!==2&&j>0){
        const y=row[i]-14
        arrow(x[j]-130,y+(i?14:-14),x[j]-130,y+(i?-14:14),col,4,10)
       }
      })
    }
   }
   fade(q(5),()=>hline(922,597,1508,blue,4))
   fade(q(6),()=>{hline(616,452,1489,A,3);hline(616,564,1489,B,3)})
  } else if(idx===8){
   header('Pequim pagaria pela abertura?',66)
   const alt=q(2),other=q(4)
   fade((1-q(1,-.38,.5))*q(0,-.3,.6),()=>{
     globe(800,437,1.25,blue,t)
     mid('Uma decisão para os dois países',800,665,39,blue,true)
   })
   for(const [x,col,i] of [[451,A,0],[1150,B,1]]){
    fade(i?other:q(1),()=>{
     mid(i?'Washington retira':'Washington mantém',x,303,38,col,true)
     mid('a exigência em B',x,352,38,col,true)
     fade(i?1:1-alt,()=>{
      mid(i?'Pequim financia a abertura':'Supondo a abertura',x,459,34,navy)
      num(i?'56%':'49,82%',x,581,81,blue)
      mid(i?'Fatia americana mundial':'Fatia americana hipotética',x,640,29,muted)
     })
     if(!i)fade(alt,()=>{
      mid('Pequim retém os pesos',x,459,34,navy)
      fade(q(3,.3),()=>{num('51,40%',x,581,81,blue);mid('Fatia americana mundial',x,640,29,muted)})
     })
    })
   }
   fade(q(1),()=>path([[800,250],[800,665]],line,2))
   fade(q(5),()=>mid('Neste exemplo, os dois governos preferem a abertura.',800,740,37,teal,true))
  } else {
   header('O que os 56% escondem?',70)
   const v=q(1,.45,1.7)
   for(const [i,col,y] of [[0,A,402],[1,B,604]]){
    const x=lerp(464,202,v)
    mid('País '+(i?'B':'A'),x,y-77,37,col,true)
    num('56%',x,y,64,col)
    fade(ease((v-.82)/.18),()=>{
     mid(i?'+16 pontos':'−6,8 pontos',531,y-9,38,col,true)
     arrow(334,y-13+(i?18:-18),334,y-13+(i?-18:18),col,6,15)
    })
   }
   fade(1-v,()=>{globe(1126,450,1.34,blue,t);mid('Mesmo resultado final',1126,674,35,blue,true)})
   fade(v,()=>{
    path([[760,278],[760,666]],line,2)
    for(let i=0;i<3;i++)fade(q(2+i),()=>{
     const y=353+i*119
     disc(842,y-11,8,[blue,red,teal][i])
     text(['Contratos para a mesma tarefa','Perda esperada antes da compra','Exigências de Washington'][i],872,y,34,navy,true)
    })
    fade(q(5),()=>mid('AI Diffusion under the Threat of Economic Coercion',800,740,38,blue,false,true))
   })
  }
 })
 // Faixa reservada às legendas. Não há lacuna entre falas nem nas transições.
 const cue=captions.findLast(cue=>cue.start<=t)
 const lines=cue.txt.split('\n')
 box(90,762,1420,94,navy,'',10)
 for(const [i,line] of lines.entries()){
   mid(line,800,lines.length===1?821:800+40*i,34,'#ffffff',true)
   if(g.measureText(line).width>1360)throw Error('Legenda longa: '+line)
 }
 for(const z of seq){
  const x=90+1420*z.start/duration,y=90+1420*z.end/duration-9
  hline(x,866,y,line,3)
  if(t>z.start)hline(x,866,lerp(x,y,clamp((t-z.start)/(z.end-z.start))),blue,4)
 }
}
async function render(){
 if(process.argv.includes('--preview')){
   for(const [i,s] of seq.entries()){
    for(const [j,cue] of s.cues.entries()){
      draw(cue.end-.46)
      fs.writeFileSync('build/'+String(i+1).padStart(2,'0')+'-'+(j+1)+'.png',c.toBuffer('image/png'))
    }
   }
   return
 }
 const ff=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgba','-video_size',W+'x'+H,'-framerate',String(fps),'-i','pipe:0','-f','s16le','-ar','24000','-ac','1','-i','build/voz.pcm','-map','0:v','-map','1:a','-c:v','libx264','-threads','6','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','144k','-ar','48000','-metadata:s:a:0','language=por','-metadata','title=Uma abertura, dois efeitos opostos | Dora · legendas permanentes','-movflags','+faststart',out+'.mp4'],{stdio:['pipe','inherit','inherit']})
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
