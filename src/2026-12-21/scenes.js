const S=(i,j)=>SS[i][j||0], L=i=>SS[i][0]-0.06, END=S(14)-0.15;
const c=(i,j,s)=>[S(i,j)-.05,s], R=s=>`<span class="r">${s}</span>`, Q=s=>`<span>${s}</span>`;
let CAP=[c(0,1,'She makes '+Q('gingerbread houses.')),c(1,0,"It's "+Q('four days')+' to Christmas.'),c(1,1,'And '+R('not one order.')),c(2,0,'Then she finds '+Q('a folder')+' on her phone.'),c(2,1,Q('Message requests.')),
c(3,0,"She's "+R('never opened it.')),c(3,1,"And they're "+Q('all in there.')),c(4,0,'Forty customers, '+R('waiting for a reply.')),c(4,1,"This bloke's been here "+Q('since Easter.')),c(5,0,''),
c(6,0,"Someone's "+Q('serving them.')),c(6,1,"It's her rival, from "+R('Sugar&nbsp;Lane.')),c(7,0,`"Lovely queue, ${Q('Nell."')}`),c(7,1,`"Mind if ${R('I take it?"')}`),
c(8,0,'That night, she answers '+Q('every single one.')),c(8,1,'Then she puts up a proper '+Q('order page.')),c(9,0,"Next morning, the oven "+Q("doesn't stop.")),c(10,0,'Then '+Q('one more request')+' pops up.'),c(10,1,"It's "+R('Sugar&nbsp;Lane.')),
c(11,0,`"We've ${R('sold out."')}`),c(11,1,`"Can you make me ${Q('fifty?"')}`),c(12,0,'Of '+Q('course she can.')),c(12,1,"She'll "+Q('get back to him.')),c(12,2,Q('After Easter.')),c(13,0,'Sell on '+Q('social media?')),c(13,1,'Check your '+Q('message requests.'))];
const hO=S(0,1)-.06,WIPE=[hO,L(1),L(8),L(9),L(13)];
const WARM='radial-gradient(ellipse 900px 800px at 40% 52%,rgba(255,226,150,.34),rgba(255,210,140,0) 72%)',MORN='radial-gradient(ellipse 900px 760px at 74% 38%,rgba(255,236,190,.42),rgba(255,214,160,0) 72%)',DARK='linear-gradient(rgba(24,14,58,.5),rgba(40,14,52,.3))',COOL='radial-gradient(ellipse 800px 700px at 50% 46%,rgba(120,240,232,.2),rgba(69,217,209,0) 72%)';
/* the people waiting, back row first: who, x, y, scale, chair colour, what they asked */
const ROWS=[[['c6',-130,760,.62],['c2',140,750,.62],['c4',410,762,.62],['c3',680,752,.62],['c5',940,760,.62]],[['c5',-60,880,.84],['c1',290,868,.84],['c6',640,880,.84],['c2',970,872,.84]],[['c3',-90,1010,1.12],['c4',360,1000,1.12],['c1',800,1010,1.12]]];
const CH=['#1AA6A0','#C75B8A','#8E5BD0','#E08A2E'];
function crowd(t,o){o=o||{};let n=0;return ROWS.map((r,ri)=>`<g opacity="1">`+r.map(([w,x,y,s],i)=>{n++;if(o.skip&&o.skip.includes(ri+'-'+i))return '';const sd=n*1.7,u=o.wave?eb(p(t,o.wave+ri*.1+i*.07,o.wave+ri*.1+i*.07+.3)):0,hop=o.wave||o.cheer?Math.abs(Math.sin(t*7+sd))*10*Math.min(1,u+(o.cheer?1:0)):0,wv=Math.sin(t*10+sd)*26;
  const up=[330,lerp(560,250,u)],q={P:{},dy:Math.sin(t*2+sd)*4-hop,mouth:o.wave?(u>.5?'grin':'flat'):o.mouth||(n%3?'flat':'frown'),brow:o.wave?6:-8,browY:o.wave?-6:0,ex:o.look?o.look(x):Math.sin(t*.9+sd)*9,ey:o.wave?-2:3,eye:blinkAt(t,sd),tilt:o.wave?Math.sin(t*5+sd)*4:Math.sin(t*1.1+sd)*3,ch:CH[n%4],lh:[130,610],rh:o.wave?[up[0]+(u>.5?wv:0),up[1]]:[270,610],rp:o.wave?null:['phoneback',-8,-30,-8],kick:o.wave?undefined:(n%2?.5+.5*Math.sin(t*6+sd):undefined)};
  if(o.cash&&(n%2)){q.rh=[330+wv*.4,260];q.rp=['note',0,-34,Math.sin(t*9+n)*10];q.mouth='grin';q.brow=6;}
  if(o.buy&&!(n%2)){q.lh=[120,600];q.rh=[280,600];q.rp=null;q.mouth='grin';q.brow=6;}
  return G(x,y,s,sit(w,q)+(o.buy&&!(n%2)?gb(200,650,.6,n):''));}).join('')+`</g>`+(ri<2?`<rect x="-400" y="600" width="1880" height="1500" fill="#1B2257" opacity="${[.34,.2][ri]*(o.dim===undefined?1:o.dim)}"/>`:'')).join('');}
const easter=(x,y,s,t,o)=>G(x,y,s,sit('eas',Object.assign({P:{cob:1},ch:'#8E5BD0',mouth:'flat',brow:-8,eye:.55,ear:Math.sin(t*1.8)*4,lh:[150,600],rh:[262,590],rp:['egg',-20,-44,-6]},o||{})));
window.render=function(t){
  uid=0;const br=Math.sin(t*2.2)*4,bl=blinkAt(t,.4);
  ['nt','nv','nc','st1'].forEach(k=>$(k).style.opacity=0);$('rh').style.opacity=0;
  let B='',Gd='',M='',F='',O='',A='',cm=[0,0,1],ds=[.4,1,1.6],light='none',shade='none',veil=0;
  const pop=(id,a,b)=>{if(t>=a&&t<b)show($(id),win(t,a,b,.1),0,.6+.4*eb(p(t,a,a+.28)));};
  const stamp=(id,a,b)=>{if(t>=a&&t<b){const h=eb(p(t,a,a+.28));$(id).style.opacity=1-p(t,b-.1,b);$(id).style.transform=`rotate(-4deg) scale(${1.5-.5*h})`;}};
  const nell=(x,y,s,o)=>G(x,y,s,person('nell',Object.assign({dy:br,eye:bl},o)));
  const steam=(x,y,n)=>N(n||5,i=>{const u=(t*.6+i/(n||5))%1;return `<circle cx="${x+Math.sin(u*6+i)*26}" cy="${y-u*260}" r="${22+u*50}" fill="url(#gSm)" opacity="${(1-u)*Math.min(1,u*6)}"/>`;});
  if(t<hO){ /* ============ HOOK: forty customers with their noses on the glass ============ */
    const kn=j=>Math.max(0,Math.sin(t*15+j*2.1)),sh=Math.sin(t*46)*5*Math.max(.35,1-p(t,.5,1.1));
    B=kitB(t,true,{wx:-40,wy:620});light=`radial-gradient(ellipse 620px 760px at 66% 64%,rgba(150,250,240,.42),rgba(69,217,209,0) 72%)`;shade='linear-gradient(rgba(30,14,60,.34),rgba(30,14,60,.2))';A=snow(t,0,1);
    M=nell(-105,700,1.62,{mouth:'bigo',brow:-18,browY:-18,ex:13,ey:7,eye:1.25,tilt:-7+Math.sin(t*9)*2,lh:[60,560],rh:[240,560]});
    const pal=(x,y,sk,j)=>{const k=kn(j);return `<g transform="translate(${x} ${y-k*16}) scale(${1.05-.08*k})"><path d="M-34 30 Q-44 -20 0 -24 Q44 -20 34 30 Q24 56 0 56 Q-24 56 -34 30Z" fill="${sk}"/>${[-30,-10,10,30].map((q,m)=>`<path d="M${q} -10 V${-58+Math.abs(m-1.5)*9}" stroke="${sk}" stroke-width="19" stroke-linecap="round"/>`).join('')}<ellipse cy="14" rx="20" ry="17" fill="#fff" opacity=".28"/></g>`;};
    const fc=(w,x,y,s,o,j)=>G(x,y+Math.sin(t*6+j)*7,s,person(w,Object.assign({mouth:'bigo',brow:-14,browY:-8,ex:Math.sin(t*4+j)*6-4,ey:-2,tilt:Math.sin(t*5+j)*6,lh:[110,620],rh:[290,620]},o)))+`<ellipse cx="${x+200*s}" cy="${y+262*s+Math.sin(t*6+j)*7}" rx="${26*s}" ry="${17*s}" fill="#FF9C8C" opacity=".6"/>`;
    const ui=`<rect x="-297" y="-512" width="594" height="1024" fill="url(#gRoom)"/><g>${fc('c3',-340,-560,.92,{},1)}${fc('c5',-60,-570,.92,{mouth:'o'},2)}</g><rect x="-297" y="-512" width="594" height="1024" fill="#27306B" opacity=".25"/>${fc('c6',-350,-300,1.02,{mouth:'talk'},3)}${fc('c4',-30,-310,1.02,{},4)}<rect x="-297" y="-512" width="594" height="1024" fill="#27306B" opacity=".12"/>${fc('c1',-370,-30,1.2,{},5)}${fc('c2',-100,-30,1.24,{mouth:Math.sin(t*12)>0?'bigo':'talk'},6)}${pal(-216,-120,'#D9A277',1)}${pal(222,-150,'#F0C6A6',2)}${pal(-10,-40,'#6E4630',3)}${pal(-222,330,'#8A5A3C',4)}${pal(214,380,'#F2CBB0',5)}${pal(10,420,'#F2CBB0',6)}<ellipse cx="30" cy="318" rx="110" ry="60" fill="#fff" opacity="${.14+.12*Math.sin(t*6)}"/>`;
    O=`<g transform="translate(${700+sh} ${1290}) rotate(${5+sh*.35}) scale(${1.0+.02*Math.sin(t*7)})">${phone(t,ui)}<g transform="translate(236 -500)"><circle r="78" fill="${RD}" stroke="#fff" stroke-width="9"/>${T(0,27,76,'#fff','40','middle',900)}</g></g><g stroke="#D1976F" stroke-width="4" fill="#F0C09C">${[0,1,2,3].map(i=>`<rect x="${322+i*5-(i%3?8:0)+sh}" y="${1372+i*58}" width="${118-(i===3?20:0)}" height="56" rx="28"/>`).join('')}</g>`;
    cm=kf(t,[[0,0,30,1.08],[hO,0,10,1.0]]);O=`<g transform="translate(540 1100) scale(${1.07-.07*eio(p(t,0,hO))}) translate(-540 -1100)">${O}</g>`;
  }
  else if(t<L(1)){ /* ============ SHE MAKES GINGERBREAD HOUSES ============ */
    const a=hO,k=eio(p(t,a-.1,L(1)-.45)),px=lerp(640,900,k)+Math.sin(t*16)*12,py=lerp(930,905,k)+Math.sin(t*8)*8;B=kitB(t,true,{wx:-30,wy:560});light=WARM;
    Gd=shelf(840,4)+gb(720,838,.62,1)+gb(1010,838,.62,3);
    M=nell(-60,680,1.55,{mouth:'grin',brow:6,browY:-6,ex:14,ey:8,tilt:5,lh:[190,520],rh:[(px+60)/1.55,(py-680)/1.55],rp:['pbag',0,40,8]})+counter(1500)+`<ellipse cx="800" cy="1490" rx="270" ry="40" fill="#fff"/><ellipse cx="800" cy="1484" rx="250" ry="32" fill="#E9F7F4"/>`+gb(790,1480,1.18,0,{k:lerp(.12,1,k)})+gm(330,1500,.85,t,{a:-40+Math.sin(t*12)*25,b:-40-Math.sin(t*12)*25,ex:8});
    cm=kf(t,[[a,90,20,1.14],[L(1),10,10,1.0]]);pop('nt',a+.12,L(1)-.1);
  }
  else if(t<L(2)){
    const a=L(1),b=S(1,1)-.05;
    if(t<b){ /* ---- four days to go: the calendar biscuits get eaten ---- */
      B=kitB(t,true,{wx:-420,wy:560});light=WARM;const bt=p(t,a+.35,a+.75);
      M=`<g transform="translate(500 960) rotate(${Math.sin(t*2)*1.2})"><path d="M-300 -330 Q0 -520 300 -330" stroke="#fff" stroke-width="10" fill="none"/><rect x="-390" y="-330" width="780" height="820" rx="50" fill="#7A3F18" opacity=".35" transform="translate(14 22)"/><rect x="-390" y="-330" width="780" height="820" rx="50" fill="url(#gGing)"/><rect x="-390" y="-330" width="780" height="820" rx="50" fill="url(#pGing)"/><rect x="-360" y="-300" width="720" height="760" rx="36" fill="none" stroke="#fff" stroke-width="12" stroke-dasharray="2 26" stroke-linecap="round"/>${T(0,-190,92,'#fff','December','middle',900,'Inter Display')}${N(8,i=>{const d=18+i,x=-255+(i%4)*170,y=-60+Math.floor(i/4)*250,gone=d<21||(d===21&&bt>=1),sc=d===21?1+.18*Math.sin(bt*3.14):1;return `<g transform="translate(${x} ${y}) scale(${sc})"><circle r="74" fill="${gone?'#8F4F22':['#FF6F91','#45D9D1','#FFD94A','#8E5BD0'][i%4]}" stroke="#fff" stroke-width="${gone?4:9}"/>${gone?N(5,j=>`<circle cx="${-40+rnd(i*5+j)*80}" cy="${-30+rnd(i*7+j)*70}" r="${4+rnd(j+i)*7}" fill="#D08A4A"/>`):''}${T(0,26,74,gone?'#C98A52':d===24?'#5a3a08':'#fff',d,'middle',900)}</g>`;})}${T(0,425,84,'#fff','4 days to go','middle',900,'Inter Display')}</g>`+gm(860,1650,1.35,t,{a:-60,b:lerp(-20,-70,bt),m:'o',ex:-8,ey:-6});
      cm=kf(t,[[a,0,-40,1.0],[b,0,20,1.1]]);
    }else{ /* ---- not one order, houses up to the ceiling ---- */
      const w=p(t,b,b+.5);B=kitB(t,true,{wx:380,wy:470});light='none';shade='linear-gradient(rgba(60,30,90,.2),rgba(60,30,90,.12))';
      M=[[60,1480,.8,1],[50,1220,.72,2],[70,985,.66,0],[960,1480,.82,3],[980,1210,.74,1],[950,965,.66,2],[985,740,.58,0]].map(([x,y,s,i],j)=>gb(x,y,s*eb(p(t,b-.3+j*.05,b+j*.05)),i,{r:Math.sin(t*2+j)*1.2*(j%3)})).join('');
      M=nell(200,700,1.55,{mouth:'frown',brow:-14,browY:4,ex:Math.sin(t*2)*8,ey:9,eye:bl*.75,tilt:-13,lh:[96,408],rh:[290,560]})+M+counter(1490)+gm(560,1500,.72,t,{a:-20,b:20,m:'sad',ey:6,tilt:8});
      cm=kf(t,[[b,0,30,1.0],[L(2),0,40,1.09]]);pop('nc',b+.2,L(2));
    }
  }
  else if(t<L(3)){ /* ============ THE FOLDER ============ */
    const a=L(2),b=S(2,1)-.05,tp=b+.85;B=kitB(t,true,{wx:380,wy:470});Gd=shelf(840,4)+gb(120,838,.62,2)+gb(960,838,.62,0);light=COOL;veil=.75;
    const u=eb(p(t,a,a+.3)),k=eio(p(t,b-.25,b+.15)),fx=lerp(620,300,p(t,a+.3,b)),z=kf(t,[[a,0,0,1.02],[b-.3,0,0,1.06],[b+.35,-10,-300,1.5],[L(3)-.22,-10,-312,1.54],[L(3),-120,-1180,4.6]]);
    O=`<g transform="translate(${540+z[0]} ${1010+z[1]+(1-Math.min(1,u))*900}) scale(${z[2]*(.86+.14*u)}) rotate(${-2+Math.sin(t*1.5)*.6})">${phone(t,inbox(k))}${finger(lerp(330,40,eio(p(t,b-.3,b+.5))),lerp(700,352,eio(p(t,b-.3,b+.5))),t>tp&&t<tp+.12?1:0)}${tap(t,tp,40,340)}</g>`;
    cm=[0,0,1.05];
  }
  else if(t<L(4)){
    const a=L(3),b=S(3,1)-.05;
    if(t<b){ /* ---- outside the door nobody opened ---- */
      const op=p(t,b-.35,b)*.35;B=full0('url(#gHall)')+full0('url(#pBub)');Gd=`<rect x="-400" y="1500" width="1880" height="700" fill="#061317"/><path d="M-400 1500 H1480" stroke="${TQ}" stroke-width="6" opacity=".5"/>`;light=`radial-gradient(ellipse 460px 560px at ${58+Math.sin(t*2)*3}% 54%,rgba(255,240,180,.42),rgba(255,230,150,0) 74%)`;shade='radial-gradient(ellipse 900px 1000px at 60% 55%,rgba(0,0,0,0),rgba(2,10,14,.6))';
      const tz=p(t,a,b);
      M=door(690,1530,1.12,op,{badge:'40',inner:`<rect x="-204" y="-830" width="408" height="832" fill="#FFF0B8" opacity=".25"/>`})+spider(935,560,760+Math.sin(t*2)*60,.9,t)+web(1000,520,1.5,-1);
      M+=nell(-70,770,1.42,{mouth:'o',brow:-14,browY:-10,ex:13,ey:-3,tilt:4,lh:[120,560],rh:[lerp(330,392,tz),lerp(470,430,tz)],lp:['torch',70,-60,64]})+gm(150,1640,.9,t,{a:30,b:-70,m:'o',ex:8,tilt:Math.sin(t*30)*3});
      F=`<rect x="-400" y="1720" width="1880" height="500" fill="#030a0c"/>`;cm=kf(t,[[a,-10,0,1.0],[b,90,-10,1.16]]);
    }else{ /* ---- and they're all in there ---- */
      const on=b+.42,k=t<on?0:(t<on+.07?.8:t<on+.12?.2:1);B=roomB();light=COOL;
      M=lampC(210,560,t,.55*k)+lampC(860,560,t,.55*k)+`<g opacity="${.18+.82*k}">${door(540,1290,.62,0,{webs:0})}</g>`+crowd(t,{wave:on,dim:k});
      if(k<1){shade=`rgba(3,5,18,${.94*(1-k)})`;O=N(12,i=>{const [w,x,y,s]=ROWS.flat()[i],bk=t>b+.05+i*.022&&!(t>b+.26&&t<b+.32)?1:0;return `<g opacity="${bk*(1-k)}"><ellipse cx="${x+165*s}" cy="${y+236*s}" rx="${22*s+4}" ry="${26*s+4}" fill="#fff"/><ellipse cx="${x+235*s}" cy="${y+236*s}" rx="${22*s+4}" ry="${26*s+4}" fill="#fff"/><circle cx="${x+168*s}" cy="${y+238*s}" r="${10*s+2}"/><circle cx="${x+238*s}" cy="${y+238*s}" r="${10*s+2}"/></g>`;});cm=[0,0,1];ds=[0,1,1];}
      else cm=kf(t,[[on,0,0,1.0],[L(4),0,30,1.1]]);
    }
  }
  else if(t<L(5)){
    const a=L(4),b=S(4,1)-.05;
    if(t<b){ /* ---- forty people, all asking ---- */
      B=roomB();light=COOL;M=lampC(210,560,t,.5)+lampC(860,560,t,.5)+''+crowd(t,{});
      O=`<g transform="translate(540 640)"><path d="M-150 -500 V-90 M150 -500 V-90" stroke="#0a0d22" stroke-width="8"/><rect x="-250" y="-96" width="500" height="190" rx="24" fill="#0B0D0E" stroke="#4b5a66" stroke-width="6"/>${T(0,-30,46,'#fff','Now serving','middle')}${T(0,66,96,RD,'0','middle',900)}</g>`+[[250,1010,'Still open?',0],[800,930,'Hello?',.35],[300,1230,'Got any left?',.7],[770,1180,'Can I order?',1.05],[540,800,'Anyone there?',1.4]].map(([x,y,s,d],i)=>{const u=eb(p(t,a+.1+d,a+.35+d))*(1-p(t,b-.12,b));return bub(x+Math.sin(t*2+i)*5,y,s,Math.max(0,u)*1.0,{s:52});}).join('');
      cm=kf(t,[[a,-50,30,1.12],[b,60,30,1.12]]);
    }else{ /* ---- since Easter ---- */
      B=roomB();light='radial-gradient(ellipse 600px 760px at 50% 56%,rgba(255,240,190,.3),rgba(255,240,190,0) 74%)';Gd=G(-190,800,1.0,sit('c2',{mouth:'flat',ex:14,ey:0,eye:bl,ch:CH[0],lh:[130,610],rh:[270,610]}))+G(900,800,1.0,sit('c4',{mouth:'flat',ex:-14,eye:blinkAt(t,2),ch:CH[1],lh:[130,610],rh:[270,610]}))+`<rect x="-400" y="-200" width="1880" height="2320" fill="#141A48" opacity=".45"/>`;
      const h=t>b+1.35?Math.sin((t-b-1.35)*9)*Math.exp(-(t-b-1.35)*2.4):0;
      M=lampC(540,470,t,.9,420)+easter(225,640,1.62,t,{dy:br*.6,ex:t>b+1.2?0:-7,ey:t>b+1.2?0:6,eye:t>b+1.2?.95*bl:.5*bl,mouth:t>b+1.2?'side':'flat',tilt:h*5-2})+web(1000,1290,1.5,-1).replace('scale(-1.5 1.5)','scale(-1.5 -1.5)')+web(120,1300,1.4).replace('scale(1.4 1.4)','scale(1.4 -1.4)')+spider(850,200,lerp(560,800,eo(p(t,b,b+1.2)))+Math.sin(t*3)*14,1.25,t);
      cm=kf(t,[[b,0,120,1.0],[b+1.1,0,-10,1.0],[L(5),0,-20,1.12]]);
    }
  }
  else if(t<L(6)){ /* ============ AND THEN IT GOT WORSE: a shadow with a trolley ============ */
    const a=L(5),u=p(t,a,L(6)),x=lerp(1250,560,eo(u));B=roomB()+`<ellipse cx="560" cy="860" rx="620" ry="560" fill="#FFE9A0" opacity=".85"/><ellipse cx="560" cy="860" rx="760" ry="690" fill="#FFE9A0" opacity=".25"/>`;light='none';
    const sil=`<g transform="translate(${x} ${1290+Math.abs(Math.sin(t*9))*-10})" fill="#141A48"><ellipse cx="180" cy="-690" rx="78" ry="88"/><ellipse cx="180" cy="-760" rx="132" ry="22"/><rect x="112" y="-836" width="136" height="80" rx="12"/><path d="M60 0 V-420 Q70 -610 180 -610 Q300 -610 310 -420 V0Z"/><path d="M90 -520 L-60 -380" stroke="#141A48" stroke-width="50" stroke-linecap="round"/><path d="M-610 -560 H-70 L-30 -470 H-650Z"/><rect x="-600" y="-480" width="24" height="440"/><rect x="-104" y="-480" width="24" height="440"/><rect x="-620" y="-230" width="560" height="190" rx="14"/><circle cx="-520" cy="-20" r="46"/><circle cx="-160" cy="-20" r="46"/><path d="M-560 -230 v-90 l70 -70 l70 70 v90Z M-390 -230 v-90 l70 -70 l70 70 v90Z M-220 -230 v-70 l50 -50 l50 50 v70Z"/></g>`;
    Gd=sil;M=`<g transform="translate(0 210)">${ROWS[2].map(([w,X,y,s],i)=>G(X,y,s,sit(w,{mouth:'o',brow:-10,browY:-10,ex:X<x-300?14:-12+Math.sin(t*3),ey:-8,eye:1.15,tilt:X<x-300?6:-6,ch:CH[i],lh:[130,610],rh:[270,610]}))).join('')}</g>`;shade='linear-gradient(rgba(10,10,40,.28),rgba(10,10,40,.1))';
    cm=kf(t,[[a,0,0,1.0],[L(6),20,0,1.1]]);
    const k=eb(p(t,a+.02,a+.28));$('rh').style.opacity=1-p(t,L(6)-.12,L(6));$('rh').style.transform=`rotate(-3deg) scale(${1.4-.4*k})`;$('rh').style.color='#fff';shade='linear-gradient(rgba(10,10,40,.8),rgba(10,10,40,.25) 34%,rgba(10,10,40,.12))';
  }
  else if(t<L(8)){
    const a=L(6),b=S(6,1)-.05,d=L(7),e=S(7,1)-.05;B=roomB();light=COOL;
    if(t<b){ /* ---- somebody's serving them ---- */
      const x=lerp(1350,600,eo(p(t,a-.2,b)));
      M=lampC(210,560,t,.55)+lampC(860,560,t,.55)+crowd(t,{cash:1,buy:1,cheer:1,look:X=>X<x?12:-12,skip:['2-1','2-2']});
      M+=trolley(x+30,1880,1.0,t,{roll:-(x-600)/250,n:3});
      O=N(6,i=>{const u=((t-a)*.9+i/6)%1;return `<g opacity="${Math.sin(u*3.14)}">${prop('note',160+i*150+Math.sin(u*6+i)*30,1500-u*560,Math.sin(u*8+i)*40)}</g>`;});
      cm=kf(t,[[a,-30,30,1.0],[b,30,50,1.08]]);
    }else if(t<d){ /* ---- he turns round ---- */
      const k=eb(p(t,b,b+.35));light='radial-gradient(ellipse 560px 760px at 52% 56%,rgba(255,240,190,.36),rgba(255,240,190,0) 74%)';
      Gd=`<g opacity=".95">${crowd(t,{cheer:1,buy:1,skip:['2-0','2-1','2-2']})}</g><rect x="-400" y="-200" width="1880" height="2320" fill="#141A48" opacity=".5"/>`;
      M=lampC(560,470,t,.8,460)+trolley(930,1800,1.0,t,{n:2,v:1})+G(lerp(330,170,k),650,1.68,person('riv',{dy:br,mouth:k>.6?'grin':'flat',brow:t>b+.9?-6:8,browY:-8,ex:lerp(16,0,k),eye:t>b+1.0&&t<b+1.2?.1:1,tilt:lerp(12,-4,k),lh:[70,540],rh:[330,480],rp:['note',0,-34,Math.sin(t*9)*12]}));
      cm=kf(t,[[b,0,30,1.14],[b+.4,0,20,1.0],[d,0,30,1.06]]);pop('nv',b+.3,d-.06);
    }else if(t<e){ /* ---- lovely queue, Nell ---- */
      const k=eb(p(t,d+.15,d+.5)),ts=Math.max(0,Math.sin((t-d)*7));
      Gd=crowd(t,{cheer:1,buy:1,skip:['2-0','2-1','2-2']})+`<rect x="-400" y="-200" width="1880" height="2320" fill="#141A48" opacity=".5"/>`;
      M=lampC(300,470,t,.6)+nell(560,790,1.4,{mouth:'bigo',brow:-18,browY:-14,ex:-14,eye:1.2,tilt:5,lh:[130,560],rh:[290,550]})+G(-60,640,1.62,person('riv',{dy:br,mouth:Math.sin(t*15)>-.1?'talk':'grin',brow:8,browY:-8,ex:14,tilt:7*k,lh:[70,560],rh:[300,560]}));
      cm=kf(t,[[d,-20,10,1.08],[e,20,20,1.0]]);
    }else{ /* ---- and off they go ---- */
      const u=p(t,e,L(8)),x0=lerp(420,1080,u*u*.6+u*.4),st=i=>Math.sin(t*11+i*1.6);light='none';
      Gd=door(1010,1290,.98,.92,{webs:0,in:'#FFE9A0'});
      const q=['c4','c2','c1','c5','c6','c3'];
      M=lampC(200,560,t,.5)+q.map((w,i)=>{const x=x0-520-i*215;return G(x,930,.86,full(w,{step:st(i),dy:-Math.abs(st(i))*14,mouth:'grin',brow:6,ex:12,tilt:st(i)*4,lh:[250,560],rh:[330,470],rp:i%2?null:['note',10,-30,st(i)*14]}));}).reverse().join('')+G(x0-330,830,.98,full('riv',{step:st(9),dy:-Math.abs(st(9))*12,mouth:'grin',brow:8,browY:-8,ex:-10,tilt:-5+st(9)*3,lh:[330,520],rh:[370,540]}))+trolley(x0+250,1870,.82,t,{n:3,roll:x0/200});
      F=`<g transform="translate(-90 1200)">${G(0,0,1.75,person('nell',{mouth:'bigo',brow:-18,browY:-16,ex:13,ey:-6,eye:1.2,tilt:8,lh:[70,300],rh:[330,300]}))}</g>`;$('lF').style.filter='none';
      M+=F;F='';cm=kf(t,[[e,-30,0,1.0],[L(8),20,10,1.06]]);stamp('st1',e+.55,L(8)-.1);
    }
  }
  else if(t<L(9)){
    const a=L(8),b=S(8,1)-.05;
    if(t<b){ /* ============ THAT NIGHT: she answers all of them ============ */
      const k=p(t,a+.25,b-.15),n=Math.round(lerp(40,0,k));B=kitB(t,true,{wx:-30,wy:560});Gd=shelf(840,4)+gb(720,838,.62,1)+gb(1010,838,.62,3);shade=DARK;light='radial-gradient(ellipse 420px 460px at 42% 72%,rgba(140,250,240,.3),rgba(69,217,209,0) 72%)';
      const j=Math.sin(t*34)*7;M=nell(130,730,1.6,{mouth:'smile',brow:-2,ex:0,ey:12,tilt:Math.sin(t*3)*3,lh:[150,492+j],rh:[250,492-j],mid:['phoneback',200,470,0]})+counter(1530)+gm(860,1540,.95,t,{a:-50-Math.max(0,Math.sin(t*14))*30,b:-50-Math.max(0,Math.sin(t*14+3))*30,m:'smile',ex:-9});
      O=`<ellipse cx="450" cy="1440" rx="260" ry="220" fill="url(#gScr)" opacity=".4"/>`+['Yes!','Still open!','Sorry for the wait!','Of course!','All yours!','Yes, we do!','On its way!'].map((s,i)=>{const q=a+.2+i*(b-a-.5)/7,v=p(t,q,q+.85);if(v<=0||v>=1)return '';const sd=i%2?1:-1;return `<g opacity="${1-p(v,.75,1)}">${bub(390+sd*(10+v*50),860-eo(v)*350,s,.4+.6*eb(p(v,0,.35)),{s:50,bg:TQ,c:'#07090A'})}</g>`;}).join('')+`<g transform="translate(850 600) scale(${1+.05*Math.abs(Math.sin(k*60))})"><circle r="100" fill="${n?RD:'#2BA38A'}" stroke="#fff" stroke-width="11"/>${n?T(0,36,100,'#fff',n,'middle',900):`<path d="M-42 4 L-12 36 L46 -30" stroke="#fff" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`}</g>`;
      cm=kf(t,[[a,0,20,1.0],[b,0,30,1.1]]);
    }else{ /* ---- a proper order page ---- */
      const u=eb(p(t,b,b+.3)),pk=b+1.0,od=b+1.7,sel=t>pk?1:-1;B=kitB(t,true,{wx:-30,wy:560});Gd=shelf(840,4)+gb(720,838,.62,1)+gb(1010,838,.62,3);shade=DARK;light=COOL;veil=.55;
      const sz=(i,l,s)=>{const x=-172+i*172;return `<g transform="translate(${x} 205)"><rect x="-76" y="-120" width="152" height="196" rx="26" fill="${i===sel?'#DDF8F5':'#fff'}" stroke="${i===sel?'#1AA6A0':'#E3D8D2'}" stroke-width="${i===sel?9:5}"/>${gb(-3,6,s,i)}${T(0,56,36,INK,l,'middle')}</g>`;};
      const ui=`<rect x="-297" y="-512" width="594" height="1024" fill="#FFF7F1"/><rect x="-297" y="-512" width="594" height="190" fill="#D63A66"/><path d="M-297 -330 ${N(10,i=>`q6 ${30+(i%3)*16} 30 ${30+(i%3)*16} q26 0 29.4 ${-(30+(i%3)*16)} `)}V-340 H-297Z" fill="#D63A66"/>${T(0,-380,62,'#fff',"Nell's Houses",'middle',900,'Inter Display')}${gb(-6,-20,.86,0)}${T(0,52,46,INK,'Pick your size','middle')}${sz(0,'Small',.2)}${sz(1,'Medium',.26)}${sz(2,'Large',.32)}<g transform="translate(0 398) scale(${t>od&&t<od+.14?.94:1})"><rect x="-250" y="-66" width="500" height="132" rx="66" fill="${t>od+.1?'#1AA6A0':'#D63A66'}"/>${t>od+.1?T(0,20,58,'#fff','Ordered!','middle'):T(0,20,58,'#fff','Order now','middle')}</g>`;
      const fp=kf(t,[[b+.3,300,760],[pk,20,220],[pk+.3,20,220],[od,60,410],[od+.4,60,410],[od+.8,330,800]]);
      O=`<g transform="translate(540 ${1010+(1-Math.min(1,u))*900}) rotate(${-2+Math.sin(t*1.6)*.6}) scale(${1.13*(.86+.14*u)+.05*p(t,b,L(9))})">${phone(t,ui,'#FFF7F1')}${finger(fp[0],fp[1],(t>pk&&t<pk+.12)||(t>od&&t<od+.12)?1:0)}${tap(t,pk,10,200)}${tap(t,od,50,390)}</g>`+(t>od+.1?N(26,i=>{const v=p(t,od+.1,od+1.1),an=i*24*RAD;return `<rect x="${540+Math.cos(an)*v*(420+rnd(i)*260)}" y="${1450+Math.sin(an)*v*(480+rnd(i+5)*300)+v*v*260}" width="34" height="15" rx="7" fill="${['#FF6F91','#FFD94A','#45D9D1','#fff'][i%4]}" opacity="${1-v}" transform="rotate(${i*40+t*200} ${540+Math.cos(an)*v*500} ${1450+Math.sin(an)*v*600})"/>`;}):'');cm=[0,0,1.05];
    }
  }
  else if(t<L(10)){ /* ============ NEXT MORNING: the oven doesn't stop ============ */
    const a=L(9),b=L(10);B=kitB(t,false,{wx:640,wy:470});light=MORN;
    const ov=`<g transform="translate(250 1240)"><rect x="-330" y="-560" width="660" height="860" rx="50" fill="#1E6A63" transform="translate(12 18)" opacity=".4"/><rect x="-330" y="-560" width="660" height="860" rx="50" fill="#2E8F86"/><rect x="-330" y="-560" width="660" height="150" rx="50" fill="#1E6A63"/>${N(4,i=>`<g transform="translate(${-220+i*146} -485) rotate(${t*90+i*50})"><circle r="38" fill="#fff"/><path d="M0 -8 V-34" stroke="#D63A66" stroke-width="10" stroke-linecap="round"/></g>`)}<rect x="-270" y="-370" width="540" height="500" rx="40" fill="#0c0606"/><rect x="-246" y="-346" width="492" height="452" rx="28" fill="url(#gOven)"/><circle cy="-90" r="360" fill="url(#gLamp)" opacity="${.5+.2*Math.sin(t*13)}"/><path d="M-230 20 H230 M-230 -10 H230" stroke="#2b120a" stroke-width="8"/></g>`;
    const cv=N(5,i=>{const u=((t-a)*.62+i/5)%1,x=lerp(180,1420,u),hp=Math.sin(Math.min(1,u*4)*3.14)*110;return u<.02?'':gb(x,1395-hp,lerp(.5,.84,Math.min(1,u*4)),i);});
    M=ov+`<rect x="90" y="1392" width="1500" height="44" rx="22" fill="#33415C"/>${N(12,i=>`<circle cx="${130+((i*130+t*220)%1500)}" cy="1414" r="13" fill="#8FA2C8"/>`)}`+cv+steam(250,900,6);
    M+=nell(480,560,1.38,{mouth:'grin',brow:8,browY:-8,ex:-12,ey:4,tilt:Math.sin(t*8)*4,lh:[60,300+Math.sin(t*12)*20],rh:[340,300-Math.sin(t*12)*20]}).replace(/^/,'')+`<rect x="440" y="1392" width="1200" height="44" rx="22" fill="#33415C"/>${N(9,i=>`<circle cx="${470+((i*130+t*220)%1130)}" cy="1414" r="13" fill="#8FA2C8"/>`)}`+N(5,i=>{const u=((t-a)*.62+i/5)%1,x=lerp(180,1420,u);return x>430?gb(x,1395,.84,i):'';});
    M+=counter(1560)+gm(180,1600,1.05,t,{a:-70+Math.sin(t*12)*22,b:-20-Math.sin(t*12)*40,ex:9});
    O=N(5,i=>{const q=a+.25+i*.3,u=eb(p(t,q,q+.25));return u<=0?'':G(150+i*170,470+Math.sin(t*3+i)*5,Math.max(0,u),`<rect x="-68" y="-24" width="136" height="150" rx="10" fill="#fff" transform="rotate(${(i%2?3:-3)})"/><rect x="-16" y="-40" width="32" height="34" rx="6" fill="#D63A66"/>${T(0,48,36,INK,'Order','middle')}<path d="M-26 84 L-8 102 L28 66" stroke="#1AA6A0" stroke-width="13" fill="none" stroke-linecap="round" stroke-linejoin="round"/>`);});
    cm=kf(t,[[a,-30,20,1.08],[b,20,20,1.0]]);
  }
  else if(t<L(11)){
    const a=L(10),b=S(10,1)-.05;
    if(t<b){ /* ============ ONE MORE REQUEST ============ */
      const q=a+.55,u=eb(p(t,q,q+.25)),bz=t>q?Math.sin(t*70)*6*Math.exp(-(t-q)*2.2):0;B=kitB(t,false,{wx:-40,wy:560});Gd=shelf(840,4)+gb(720,838,.62,1)+gb(1010,838,.62,3);light=MORN;
      M=nell(-90,740,1.46,{mouth:t>q?'side':'smile',brow:t>q?-6:4,browY:t>q?-10:-4,ex:14,ey:6,tilt:6,lh:[80,560],rh:[290,540]})+counter(1540)+gm(140,1560,.85,t,{a:-20,b:-50,ex:9,m:t>q?'o':'smile'});
      O=`<g transform="translate(${735+bz} 1160) rotate(${5+bz*.3}) scale(.92)">${phone(t,inbox(eio(p(t,q-.05,q+.2)),t>q?'1':'0').replace('No new orders','40 orders today').replace("#9AA5AF",'#1AA6A0'))}</g>`+(u>0?`<g transform="translate(1000 700) scale(${u})"><circle r="70" fill="${RD}" stroke="#fff" stroke-width="9"/>${T(0,26,74,'#fff','1','middle',900)}</g>`:'');
      cm=kf(t,[[a,0,20,1.0],[b,20,20,1.06]]);
    }else{ /* ---- guess who's in the waiting room ---- */
      const k=eio(p(t,b,b+.3));B=roomB();light=COOL;Gd=N(5,i=>G([-150,110,370,630,890][i],770,.6,`<rect x="26" y="430" width="348" height="380" rx="44" fill="${CH[i%4]}"/><rect x="22" y="786" width="356" height="50" rx="24" fill="${CH[i%4]}"/><path d="M60 830 V1050 M340 830 V1050" stroke="#0E1230" stroke-width="20" stroke-linecap="round"/>`))+`<rect x="-400" y="600" width="1880" height="1500" fill="#141A48" opacity=".45"/>`;
      M=lampC(540,470,t,.95,400)+G(305,870,1.18,sit('riv',{dy:br*.6,mouth:'side',brow:-12,browY:-6,ex:Math.sin(t*5)*10,ey:-3,eye:bl,tilt:-3,ch:CH[0],P:{},lh:[140,600],rh:[260,600],kick:.5+.5*Math.sin(t*9)}));
      const w=1080*(.5+k*.8);O=k<1?`<path d="M-10 -10 H1090 V1930 H-10Z M${540-w*.5} ${960-w*.95} h${w} v${w*1.9} h${-w}Z" fill="#0B0D0E" fill-rule="evenodd"/>`:'';
      cm=kf(t,[[b,0,30,.98],[L(11),0,40,1.1]]);pop('nv',b+.3,L(11)-.05);
    }
  }
  else if(t<L(12)){ /* ============ CAN YOU MAKE ME FIFTY ============ */
    const a=L(11),b=S(11,1)-.05;B=roomB();light='radial-gradient(ellipse 620px 760px at 50% 56%,rgba(255,240,190,.3),rgba(255,240,190,0) 74%)';
    if(t<b){M=lampC(540,470,t,.8,460)+trolley(720,1800,1.12,t,{n:0,sold:1})+G(-80,650,1.62,person('riv',{dy:br,mouth:Math.sin(t*14)>0?'talk':'frown',brow:-16,browY:-4,ex:12,ey:4,eye:bl,tilt:-6,lh:[70,560],rh:[330,520]}))+N(3,i=>{const u=((t-a)*.8+i/3)%1;return `<circle cx="${690+i*70+Math.sin(u*9)*20}" cy="${1320-u*300}" r="8" fill="#D08A4A" opacity="${1-u}"/>`;});cm=kf(t,[[a,30,20,1.08],[b,-10,20,1.0]]);}
    else{const j=Math.sin(t*20)*4;M=lampC(540,470,t,.9,460)+G(130,650,2.02,person('riv',{dy:br+j*.5,mouth:Math.sin(t*14)>-.2?'talk':'smile',brow:-20,browY:-10,ex:0,ey:-3,eye:1.2,tilt:Math.sin(t*3)*5,lh:[180,470+j],rh:[220,470+j]}));cm=kf(t,[[b,0,40,1.0],[L(12),0,50,1.12]]);}
  }
  else if(t<L(13)){
    const a=L(12),b=S(12,1)-.05,d=S(12,2)-.05;
    if(t<b){ /* ---- course she can ---- */
      B=kitB(t,false,{wx:590,wy:520});Gd=shelf(840,4).replace(/^/,'')+gb(60,838,.62,2);light=MORN;const wk=t>a+.35&&t<a+.6?.08:1;
      M=nell(150,660,1.8,{mouth:'grin',brow:t>a+.3?-7:6,browY:-10,ex:0,eye:wk*bl,tilt:-6*eio(p(t,a,a+.4)),lh:[110,560],rh:[318,470],rp:['phone',0,-40,8]})+counter(1620)+gm(890,1640,1.1,t,{a:-30,b:-60,m:'smile',ex:-9,tilt:-6});cm=kf(t,[[a,0,20,1.0],[b,0,20,1.08]]);
    }else if(t<d){ /* ---- the door shuts on him ---- */
      const cz=1-eio(p(t,b+.1,d-.28)),sh=t>d-.28?Math.sin(t*80)*9*Math.exp(-(t-d+.28)*9):0;B=full0('url(#gHall)')+full0('url(#pBub)');Gd=`<rect x="-400" y="1500" width="1880" height="700" fill="#061317"/><path d="M-400 1500 H1480" stroke="${TQ}" stroke-width="6" opacity=".5"/>`;light=`radial-gradient(ellipse 560px 700px at 62% 52%,rgba(255,240,180,${.2+.25*cz}),rgba(255,230,150,0) 74%)`;
      M=door(660+sh,1530,1.24,cz*.98,{webs:0,badge:'1',in:'#27306B',inner:`<rect x="-204" y="-830" width="408" height="832" fill="url(#gRoom)"/>${G(-150,-640,.86,person('riv',{mouth:'bigo',brow:-18,browY:-12,ex:-8,eye:1.2,tilt:5,lh:[80,300],rh:[330,300]}))}`});
      M+=nell(-130,770,1.42,{mouth:'grin',brow:8,browY:-8,ex:t>d-.6?0:13,ey:0,tilt:-4,lh:[80,560],rh:[392,430]})+gm(960,1650,.95,t,{a:-40+Math.sin(t*13)*30,b:-40,m:'smile'});cm=kf(t,[[b,30,0,1.06],[d,10,0,1.0]]);
    }else{ /* ---- after Easter ---- */
      B=roomB();light='radial-gradient(ellipse 600px 760px at 50% 56%,rgba(255,240,190,.3),rgba(255,240,190,0) 74%)';
      const u=eb(p(t,d+.12,d+.4));M=lampC(540,470,t,.9,420)+G(225,640,1.62,sit('riv',{P:{boater:false,bunny:true,tache:false,bigbeard:'#4A3A30',beardD:'#2A1A14',cob:1},dy:br*.6,mouth:'flat',brow:-12,browY:4,ex:0,ey:0,eye:.6*bl,ear:Math.sin(t*2)*5,tilt:-3,ch:'#1AA6A0',lh:[150,600],rh:[262,590],rp:['egg',-20,-44,-6]}))+web(1000,1290,1.5,-1).replace('scale(-1.5 1.5)','scale(-1.5 -1.5)')+web(120,1300,1.4).replace('scale(1.4 1.4)','scale(1.4 -1.4)')+spider(860,200,760+Math.sin(t*3)*16,1.25,t);
      M+=N(9,i=>{const v=((t*.35)+rnd(i))%1;return `<path d="M0 0 q14 -20 0 -34 q-14 14 0 34Z" fill="${['#FF9DB5','#FFD94A','#B9E8C0'][i%3]}" transform="translate(${rnd(i+20)*1080} ${300+v*1500}) rotate(${v*400+i*40}) scale(1.3)"/>`;});
      cm=kf(t,[[d,0,20,1.16],[d+.3,0,20,1.0],[L(13),0,10,1.07]]);
    }
  }
  else{ /* ============ CHECK YOURS ============ */
    const a=L(13),b=S(13,1)-.05,u=eb(p(t,b,b+.3)),k=eio(p(t,b+.35,b+.6));B=kitB(t,false,{wx:640,wy:470});Gd=shelf(900,4)+gb(60,898,.62,2)+gb(980,898,.62,3);light=MORN;
    const x=lerp(150,-110,eio(p(t,b-.15,b+.2)));
    M=nell(x,700,lerp(1.7,1.52,eio(p(t,b-.15,b+.2))),{mouth:Math.sin(t*14)>-.1&&t<END-.25?'talk':'grin',brow:6,browY:-6,ex:t>b+.1&&t<b+.7?14:0,ey:t>b+.1&&t<b+.7?4:0,tilt:Math.sin(t*3)*3,lh:[80,500],rh:t>=b-.1?[340,520]:[300,300+Math.sin(t*9)*12]})+counter(1600)+gm(t<b?880:250,1630,1.05,t,{a:-30,b:t<b?-30:-60+Math.sin(t*10)*14,ex:t<b?-8:9});
    if(t>=b-.02)O=`<g transform="translate(760 ${1170+(1-Math.min(1,u))*1100}) rotate(4) scale(.96)">${phone(t,inbox(k,'?'))}${tap(t,b+.75,40,330)}</g>`;
    cm=kf(t,[[a,0,10,1.05],[b,0,10,1.0],[END+.3,0,10,1.06]]);
  }
  SET('sB',B);SET('sG',Gd);$('sM').innerHTML=M;$('sF').innerHTML=F;$('air').innerHTML=A;$('ov').innerHTML=O;
  $('light').style.background=light;$('shade').style.background=shade;$('veil').style.opacity=veil;
  ['lB','lG','lM','lF'].forEach((id,i)=>{const d=[ds[0],.7,ds[1],ds[2]][i];$(id).style.transform=`translate(${-cm[0]*d}px,${-cm[1]*d}px) scale(${1+(cm[2]-1)*d})`;});
  const ho=p(t,hO-.12,hO);$('HT').style.opacity=1-ho;
  if(ho<1){const h0=eo(p(t,0,.4));$('hk1').style.transform=`translateX(${(1-h0)*-26}px)`;$('hk2').style.transform=`rotate(${-2+Math.sin(t*5)*.8}deg) scale(${1.07-.07*eb(p(t,.1,.5))})`;}
  let w0='';WIPE.forEach((x,i)=>{w0+=icing(t-x,i);});SET('wipe',w0);
  setCap(t,CAP,hO+.02,END);
  const w=eio(p(t,END,END+.3));$('E').style.clipPath=`inset(${(1-w)*100}% 0 0 0)`;
  if(w>0){show($('ep'),p(t,END+.12,END+.2),0,.8+.2*eb(p(t,END+.12,END+.45)));const e2=eo(p(t,END+.35,END+.65));show($('ep2'),e2,(1-e2)*40);
    $('eS').innerHTML=`<clipPath id="ec"><rect x="0" y="-200" width="1080" height="774"/></clipPath><g clip-path="url(#ec)">${G(80,70,1.2,person('nell',{dy:br,lh:[30,250+Math.sin(t*6)*14],rh:[330,480],mouth:'grin',brow:8,browY:-6,tilt:-3}))}${G(560,90,1.2,person('riv',{P:{boater:false,bunny:true},ear:Math.sin(t*3)*5,dy:-br,lh:[80,480],rh:[340,440],rp:['egg',0,-50,8],mouth:'flat',brow:-10,browY:2,ex:-10,tilt:4}))}${gm(540,572,.9,t,{a:-50+Math.sin(t*8)*20,b:-50-Math.sin(t*8)*20})}</g><rect x="90" y="574" width="900" height="8" rx="4" fill="#1AA6A0"/>`;
    const be=eo(p(t,END+.35,END+.7));show($('eS'),be,(1-be)*60);
    show($('elogo'),p(t,END+.5,END+.65),(1-eb(p(t,END+.5,END+.85)))*30);show($('e3'),p(t,END+.7,END+.8),0,.8+.2*eb(p(t,END+.7,END+1)));const e4=eo(p(t,END+.85,END+1.1));show($('e4'),e4,(1-e4)*20);}
};
document.fonts.ready.then(()=>render(0));render(0);
