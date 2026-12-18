const fs=require('node:fs'), assert=require('node:assert/strict');
const csv=name=>fs.readFileSync('figures/'+name+'.csv','utf8').trim().split(/\r?\n/).slice(1).map(x=>x.split(','));
const eq=(a,b)=>assert(Math.abs(a-b)<1e-10,[a,b].join(' vs '));
function zero(f,x,y){
  assert(f(x)<=0 && f(y)>=0);
  for(let i=0;i<65;i++){const z=(x+y)/2; if(f(z)>0)y=z;else x=z}
  return (x+y)/2
}
const a=(n,l)=>n*l*(1-n)/.5, Q=(n,l)=>l*(1-n)*(1-a(n,l)), D=n=>n-n*n/2,
T=(n,l)=>D(n)*(1/a(n,l)-1), root=(b,l)=>zero(n=>n+Q(n,l)-b,b-l,b),
M=n=>T(n,.5)-.05+.10*(.628-n)/Q(n,.5);
const grid=csv('ia_mu_limites'), fig=csv('ia_reacao');
assert.equal(grid.length,222); assert.equal(fig.length,221);
grid.forEach((row,i)=>{
 const [b,l,r,L,K,cota]=row.map(Number);
 eq(l,i===0?.5:.25+(i-1)*.0005);eq(b,i===0?.628:.56);
 eq(root(b,l),r);eq(T(r,l)+.05,L);eq(T(b,l)-.05,K);
 eq(.5/l/(2*(1-r)**2)-(1-r)-.1/Q(b,l),cota);
 assert(L<K && cota>0);
 if(i){assert(L>1.547); const [loss,o,fixed,mandatory]=fig[i-1].map(Number);
 eq(loss,l);eq(o,b);eq(fixed,b-.456*l);eq(mandatory,r); assert(T(o,l)>1.55)}
});
const low=root(.628,.5), mid=zero(n=>M(n)-1.2,.4,.628), high=.628;
const cut=zero(l=>Q(low,l)-.16,.25,.36), B=root(.56,.25);
const prior=(.56+B)/2, closed=(low+high)/2, world=csv('ia_df3');
assert.equal(world.length,3);
[[high,.56,.56],[low,B,.56],[closed,prior,.56]].forEach((row,i)=>row.forEach((x,j)=>eq(x,+world[i][j+1])));
const V=mu=>a(low,.5)*mu-(1-a(low,.5))*D(low), profit=(n,l)=>n*(1-Q(n,l)/l);
const full=.60*a(low,.5)-.12, constrained=full-.60*a(B,.25);
const extra=.56-high+.56-low-V(1.38), margin=.56-high+.56-profit(low,.5);
eq(full,.024);eq(extra,.004);eq(margin,.2744);assert(constrained<0);
const alt=root(.54,.25);assert(alt>low && profit(alt,.25)<profit(low,.5));
const p=(n,l)=>Math.min(1,Math.max(0,(1.55-T(n,l))/.1));
const bounds=[[.35,.4],[.4,.43]].map(([x,y])=>y+p(x,.36)*Q(x,.36));
assert(bounds[0]<.549 && bounds[1]<.463 && T(.43,.36)>1.575);
const lines=['# Independent numerical checks','Run from the project root with node quality_reports/review-formal-model/aeac0f15a667/check.cjs. All quantities are synthetic. Bisection uses 65 iterations. CSV comparisons use an absolute tolerance of 1e-10.','All assertions passed. The grid checks consistency with A.5–A.9. Uniqueness requires the analytic inequalities in the paper.','','|Quantity|Value|','|---|---|'];
const row=(k,...xs)=>lines.push('|'+k+'|'+xs.map(x=>x.toFixed(9)).join(', ')+'|');
row('Table 1, Washington, rows 2 and 3',.56-low-V(1.50),.56-low-V(1.80));
row('A.5 counterexample, open share, open and closed profits',alt,profit(alt,.25),profit(low,.5));
row('A.6 closed roots and interior expected alignment',low,mid,high,(high-mid)*a(mid,.5)/Q(mid,.5));
row('A.7 upper bounds at .36',...bounds);
row('A.7 mandatory share at .25, .33, .36',B,root(.56,.33),root(.56,.36));
row('A.8 critical open loss and minimum sampled derivative bound',cut,Math.min(...grid.map(r=>+r[5])));
row('A.9 closed, prior given release, discretion',closed,prior,.56);
row('A.9 China with discretion, China under imposed policy if opening, US and suppliers with discretion',full,constrained,extra,margin);
row('A.9 open interval for joint gains, varying B locally',T(.628,.5)-.05,1.38+extra/.24);
lines.push('','Checked 222 rows of ia_mu_limites.csv, 221 rows of ia_reacao.csv and all nine numerical cells in ia_df3.csv.');
fs.writeFileSync(__dirname+'/checks.md',lines.join('\n')+'\n');
// Referee examples. Verify signs with bisection and the buyer-weight decomposition.
const d=.628-.56,g=B-low,s=.56-B, nn=root(.56,.30),served=profit(nn,.30);
assert(nn>low && served<profit(low,.5) && Q(nn,.3)/.3>.50);
const lo=g/(g+d),hi=(g+s)/(g+s+d);
assert(lo<.5 && hi>.5);
eq((1-lo)*g-lo*d,0);eq((1-hi)*(g+s)-hi*d,0);
const note=['','## Additional adjudication checks','','At open loss .30 under mandatory certification, conditional on release, the US share is '+nn.toFixed(8)+', cutoff risk '+(Q(nn,.3)/.3).toFixed(8)+' and expected served mass '+served.toFixed(8)+' vs '+profit(low,.5).toFixed(8)+' closed.','With no high group and loss .25, the low buyer fraction must lie strictly between '+lo.toFixed(8)+' and '+hi.toFixed(8)+' for strict global reversal. Equality at the lower bound permits stagnation. These continuous shares describe the mixture calculation. Equal-size finite markets permit only attainable fractions. No funding claim follows from this interval alone.',''];
fs.appendFileSync(__dirname+'/checks.md',note.join('\n'));
const us150=.56-high+.56-low-V(1.5), risk=.456;
eq(us150,-.0248);
const testB=.35;
assert(testB>.25 && testB<low && T(testB-.25,.25)>1.55 && full>0);
const loss=.36, g2=root(.56,loss)-low;
assert(g2<0 && (g2-d)/2<0 && (.56-low-d)/2>0);
const final=['','At bO=.35 and open loss .25, T is increasing and its minimum on the new interval is '+T(testB-.25,.25).toFixed(6)+', above 1.55. The protected share is .35 and China gains '+full.toFixed(3)+'.',
'At μB=1.50, aggregate US payoff change is '+us150.toFixed(4)+' with unchanged share movements. At .36 loss and equal low and intermediate weights the prior intermediate change is '+g2.toFixed(8)+', the prior world change '+((g2-d)/2).toFixed(8)+' and discretion adds enough for +.046 worldwide, reversing the intermediate sign too.',
'At common risk .456 the private insurance comparison in L327–334 yields '+(risk*.25-d).toFixed(3)+'. At zero risk it gives '+(-d).toFixed(3)+'. Indifference occurs at '+(d/.25).toFixed(3)+'. These are conditional examples, not empirical estimates.',''];
fs.appendFileSync(__dirname+'/checks.md',final.join('\n'));
