/* 23 Dec: Hugh sells cheese. His QR code is on everything, and it goes to a page that isn't there. The QR code made of cheese cubes is the visual idea. */
const S=(i,j)=>SS[i][j||0], L=i=>SS[i][0]-0.06, END=S(13)-0.15;
const PE=(i,j)=>{const a=S(i,j),n=SS[i][(j||0)+1];return n===undefined?(SS[i+1]?SS[i+1][0]-.35:VEND):n-.3;};
const fr=(i,j,f)=>S(i,j)+(PE(i,j)-S(i,j))*f;
const PS=i=>PT[i][0], PN=i=>PT[i][1];
const c=(i,j,s,f)=>[(f?fr(i,j,f):S(i,j))-.05,s], cp=(i,s)=>[PS(i)-.05,s], R=s=>`<span class="r">${s}</span>`, Q=s=>`<span>${s}</span>`;
let CAP=[c(0,1,'He sells '+Q('cheese.')),c(1,0,'Two days to '+Q('Christmas.')),c(1,1,'And '+R('not one order.')),
c(2,0,'His '+Q('QR code')+"'s on everything."),c(2,1,'The window,'),c(2,2,'the flyers,'),c(2,3,'even '+Q('his apron.')),
c(3,0,'So he scans it '+Q('himself.')),c(3,1,R('Page not found.')),c(4,0,'He changed '+Q('his website.')),c(4,1,'The code still points at '+R('the old one.')),
c(5,0,'So people scan,'),c(5,1,R('get nothing,')),c(5,2,'and order from '+Q('The&nbsp;Big&nbsp;Cheese')+' instead.'),c(6,0,''),
c(7,0,'The Big Cheese owner '+Q('pops over.')),c(7,1,'And sticks his own code on '+R("Hugh's window.")),c(8,0,`"Just helping, ${Q('mate."')}`),
c(9,0,'That night, '+Q('Hugh sorts it.')),cp(20,Q('New codes,')),cp(21,'straight to a proper '+Q('order page.')),c(10,0,'Next morning, the orders '+Q("won't stop.")),
c(11,0,'So Hugh pops '+Q('over the road.')),c(11,1,'With a '+Q('sticker.')),c(11,2,`"Just helping, ${Q('mate."')}`),c(12,0,'Printed a '+Q('QR code?')),c(12,1,Q('Scan it yourself.'))];
const hO=S(0,1)-.06,WIPE=[hO,L(3),L(5),L(7),L(9),L(10),L(12)];
const WARM='radial-gradient(ellipse 900px 900px at 40% 40%,rgba(255,214,150,.32),rgba(255,200,130,0) 72%)',DUSK='radial-gradient(ellipse 900px 800px at 40% 60%,rgba(255,190,140,.22),rgba(255,190,140,0) 72%)',MORNL='radial-gradient(ellipse 900px 760px at 74% 30%,rgba(255,236,190,.42),rgba(255,214,160,0) 72%)',NITE='linear-gradient(rgba(8,10,40,.42),rgba(8,10,40,.2))',COOL='radial-gradient(ellipse 760px 700px at 50% 60%,rgba(120,240,232,.22),rgba(69,217,209,0) 72%)',GOLDL='radial-gradient(ellipse 800px 800px at 60% 55%,rgba(255,206,90,.34),rgba(255,190,60,0) 72%)';
const SNOW=(t,n)=>snow(t,1,n||40);
const thumb=(x,y,s,r)=>G(x,y,s,`<path d="M-30 -10 Q-34 -70 -10 -74 Q8 -76 6 -30 H44 Q66 -30 62 -6 L54 40 Q50 60 30 60 H-30Z" fill="#E2B08A"/><rect x="-62" y="-14" width="34" height="80" rx="10" fill="#16181B"/>`,`rotate(${r||0})`);
window.render=function(t){
  uid=0;const br=Math.sin(t*2.2)*4,bl=blinkAt(t,.4);
  ['nt','nv','nc','nd','st1'].forEach(k=>$(k).style.opacity=0);['nc','nd','nv','nt'].forEach(k=>$(k).style.top='1440px');$('rh').style.opacity=0;
  let B='',Gd='',M='',F='',O='',A='',cm=[0,0,1],ds=[.4,1,1.6],light='none',shade='none',veil=0;$('lF').style.filter='blur(9px)';
  const pop=(id,a,b)=>{if(t>=a&&t<b)show($(id),win(t,a,b,.1),0,.6+.4*eb(p(t,a,a+.28)));};
  const stamp=(id,a,b)=>{if(t>=a&&t<b){const h=eb(p(t,a,a+.28));$(id).style.opacity=1-p(t,b-.1,b);$(id).style.transform=`rotate(-4deg) scale(${1.5-.5*h})`;}};
  const hugh=(x,y,s,o)=>G(x,y,s,person('hugh',Object.assign({dy:br,eye:bl},o)));
  const riv=(x,y,s,o)=>G(x,y,s,person('riv',Object.assign({dy:br,eye:blinkAt(t,2.1)},o)));
  const cust=(w,x,y,s,o)=>G(x,y,s,person(w,Object.assign({dy:br*.7,eye:blinkAt(t,{c2:1.1,c4:2.7,c5:.2}[w])},o)));
  if(t<hO){ /* ============ HOOK: he scans his own code, cheese cubes tumble, Page not found ============ */
    const sh=Math.sin(t*40)*5*Math.max(.3,1-p(t,.3,1.0));
    B=shopIn(t,{});light=WARM;
    Gd=qr(140,250,800,{cheese:1,fall:.12+t*.42,seed:1,bg:false});
    M=hugh(-120,800,1.58,{mouth:'bigo',brow:-18,browY:-16,ex:14,ey:6,eye:1.25,tilt:-6+Math.sin(t*9)*2,lh:[90,560],rh:[300,470]})+ctr(1820,t,{bare:1});
    O=`<g transform="translate(${745+sh} 1260) rotate(${7+sh*.3}) scale(${.74+.015*Math.sin(t*7)})">${phone(t,notFound(t,1),'#FFF8EA')}</g>`;
    cm=kf(t,[[0,0,40,1.09],[hO,0,10,1.0]]);
  }
  else if(t<L(1)){ /* ============ HE SELLS CHEESE ============ */
    const a=hO,k=p(t,a+.15,L(1)-.2);B=shopIn(t,{});light=WARM;
    M=hugh(300,560,1.25,{mouth:'grin',brow:6,browY:-6,ex:-6,ey:-2,tilt:-4+Math.sin(t*4)*2,lh:[60,430],rh:[330,470]})+ctr(1500,t,{})+wedge(760,1030,1.3,-12+Math.sin(t*5)*6);
    A=N(6,i=>{const u=((t-a)*.5+i/6)%1;return `<circle cx="${200+i*140}" cy="${1400-u*500}" r="${6+rnd(i)*6}" fill="#FFE6A6" opacity="${(1-u)*.5}"/>`;});
    cm=kf(t,[[a,20,-120,1.15],[L(1),20,60,1.0]]);pop('nt',a+.12,L(1)-.08);
  }
  else if(t<L(2)){ /* ============ TWO DAYS TO CHRISTMAS, NOT ONE ORDER ============ */
    const a=L(1),b=L(2),k=p(t,a,b),q=S(1,1);B=shopIn(t,{});light=WARM;shade='linear-gradient(rgba(10,20,30,.15),rgba(10,20,30,.25))';
    const cal=`<g transform="translate(140 560) rotate(-3)"><rect x="-110" y="-130" width="220" height="250" rx="14" fill="#fff"/><rect x="-110" y="-130" width="220" height="70" rx="14" fill="${RD}"/>${T(0,-82,34,'#fff','DEC','middle',900)}${T(0,70,120,'#1b1f22','23','middle',900)}${t<a+.5?`<g transform="translate(0 ${-60+eio(p(t,a+.1,a+.5))*500}) rotate(${p(t,a+.1,a+.5)*60})"><rect x="-110" y="-70" width="220" height="190" fill="#fff" stroke="#ddd" stroke-width="3"/>${T(0,70,120,'#1b1f22','22','middle',900)}</g>`:''}</g>`;
    const clk=`<g transform="translate(860 620)"><circle r="96" fill="#fff" stroke="${WDD}" stroke-width="14"/><path d="M0 0 V-66" stroke="#1b1f22" stroke-width="10" stroke-linecap="round" transform="rotate(${(t-a)*720})"/><path d="M0 0 V-46" stroke="#1b1f22" stroke-width="12" stroke-linecap="round" transform="rotate(${(t-a)*60})"/></g>`;
    Gd=cal+clk;
    M=hugh(250,720,1.3,{mouth:t>q?'frown':'flat',brow:-10,browY:4,ex:-6,ey:14,eye:bl*.8,tilt:-10,lh:[110,330],rh:[250,560]})+ctr(1560,t,{till:790});
    const fly=`<g transform="translate(${540+Math.sin(t*3)*260} ${1000+Math.sin(t*5.3)*120})"><ellipse rx="12" ry="9" fill="#222"/><ellipse cx="-6" cy="-10" rx="10" ry="6" fill="#fff" opacity=".7" transform="rotate(${Math.sin(t*80)*30})"/></g>`;O=fly;
    cm=kf(t,[[a,-40,40,1.0],[b,20,60,1.12]]);pop('nd',a+.3,q-.1);$('nd').style.top='700px';pop('nc',q+.1,b-.06);$('nc').style.top='700px';
  }
  else if(t<L(3)){
    const a=L(2),b=L(3);
    if(t<S(2,1)-.05){ /* ---- his QR code: the cubes fly in and build it ---- */
      B=shopIn(t,{});veil=.55;light=WARM;const k=p(t,a,S(2,1)-.25);
      O=`<rect x="140" y="600" width="800" height="800" rx="30" fill="${CRM}" opacity="${.95*eo(p(k,.25,.85))}"/>`+qr(180,640,720,{cheese:1,k:k,seed:1,c:GRN,c2:GRND,bg:false});
      cm=[0,0,1.02];
    }else if(t<S(2,2)-.05){ /* ---- the window ---- */
      const q=S(2,1),u=p(t,q,S(2,2));B=sky('dusk');A=SNOW(t,36);light=DUSK;
      Gd=hughFront(480,1900,1.05,t,{})+street(1900,0);
      O=`<circle cx="${480-130*1.05}" cy="${1900-700*1.05}" r="${250+40*Math.sin(t*6)}" fill="none" stroke="${CH}" stroke-width="14" opacity="${.8*win(t,q,S(2,2),.15)}"/>`;
      cm=kf(t,[[q,0,80,1.0],[S(2,2),-120,-60,1.22]]);
    }else if(t<S(2,3)-.05){ /* ---- the flyers ---- */
      const q=S(2,2);B=shopIn(t,{});light=WARM;Gd=ctr(1500,t,{bare:1});
      O=N(7,i=>{const u=eo(p(t,q+i*.06,q+i*.06+.45));return u<=0?'':flyer(lerp(540,[150,380,640,880,260,760,520][i],u),lerp(1700,[700,620,700,760,1100,1120,940][i],u),1.25*u,lerp(0,[-18,-6,8,16,-10,12,-2][i],u)+Math.sin(t*3+i)*3);});
      cm=kf(t,[[q,0,0,1.0],[S(2,3),0,0,1.05]]);
    }else{ /* ---- even his apron ---- */
      const q=S(2,3),z=eio(p(t,q,b-.1));B=shopIn(t,{});light=WARM;
      M=hugh(340,600,1.5,{mouth:'grin',brow:6,browY:-6,ex:-8,ey:-4,tilt:-6,lh:[60,300],rh:[300,560],P:{}})+ctr(1900,t,{bare:1});
      cm=[lerp(0,-50,z),lerp(0,360,z),lerp(1,1.6,z)];
    }
  }
  else if(t<L(4)){
    const a=L(3),b=S(3,1)-.05;
    if(t<b){ /* ---- he scans it himself ---- */
      B=shopIn(t,{});light=WARM;veil=.55;const u=eb(p(t,a,a+.35)),z=p(t,a+.2,b);
      M=hugh(-80,820,1.5,{mouth:'flat',brow:-4,ex:14,ey:-4,tilt:4,lh:[100,560],rh:[300,560]});
      O=`<g transform="translate(560 ${1080+(1-Math.min(1,u))*900}) scale(${.84+.14*u}) rotate(${-3+Math.sin(t*1.5)*.6})">${phone(t,scanUI(t,z>.95?1:0,{z:1+z*.3}),'#20262A')}</g>`;
      cm=[0,0,1.02];
    }else{ /* ---- PAGE NOT FOUND: the Swiss cheese drops in, Hugh's face ---- */
      B=shopIn(t,{});light='radial-gradient(ellipse 700px 700px at 50% 44%,rgba(255,80,90,.25),rgba(255,80,90,0) 72%)';veil=.75;
      const k=p(t,b,b+.4),sw=Math.sin((t-b)*9)*3*Math.exp(-(t-b)*2);
      O=`<g transform="translate(540 1040) rotate(${sw})">${phone(t,notFound(t,k),'#FFF8EA')}</g>`;
      const f=eb(p(t,b+.45,b+.75));if(f>0)O+=`<g transform="translate(880 1500) scale(${f})">${face('hugh',140,{mouth:'bigo',brow:-18,browY:-14,eye:1.25,ex:0,ey:0},'#FFE3D0')}</g>`;
      cm=[0,0,1];
    }
  }
  else if(t<L(5)){ /* ============ HE CHANGED HIS WEBSITE, THE CODE STILL POINTS AT THE OLD ONE ============ */
    const a=L(4),b=S(4,1)-.05,k=p(t,b,b+.8);B=shopIn(t,{night:0});veil=.8;light=COOL;
    const oldP=`<g transform="translate(270 820) rotate(-4) scale(.5)">${phone(t,`<rect x="-297" y="-512" width="594" height="1024" fill="#D8D2C4"/>${T(0,-380,46,'#8a8070',"Hugh's Cheese",'middle',800,'Georgia')}<rect x="-230" y="-300" width="460" height="300" fill="#BDB5A4"/>${T(0,120,40,'#8a8070','Old page','middle',800)}<path d="M-297 -512 Q-200 -420 -297 -320 M-297 -512 Q-120 -470 -60 -512 M-297 -512 L-120 -360" stroke="#fff" stroke-width="4" fill="none" opacity=".8"/>`,'#D8D2C4')}</g>`;
    const newP=`<g transform="translate(${lerp(1300,800,eo(p(t,a+.1,a+.6)))} 820) rotate(4) scale(.5)">${phone(t,orderPage(t,0),'#FFF8EA')}</g><g transform="translate(800 470)" opacity="${eo(p(t,a+.4,a+.7))}"><rect x="-150" y="-44" width="300" height="88" rx="44" fill="${TQ}"/>${T(0,16,44,'#07090A','New site!','middle',900)}</g>`;
    const oldO=eo(p(t,b-.2,b+.2));
    const oldL=`<g transform="translate(270 470)"><rect x="-150" y="-44" width="300" height="88" rx="44" fill="#8a8070"/>${T(0,16,44,'#fff','Old page','middle',900)}</g>`;
    O=newP+(oldO>0?`<g opacity="${oldO}">${oldP}${oldL}</g>`:'')+`<g transform="translate(540 1500)">${qr(-120,-120,240,{c:GRND,bg:CRM,seed:1})}</g>`;
    if(k>0){const L0=[[540,1360],[540,1200],[300,1180],[280,1110]];let d='';const n=Math.max(1,Math.round(k*60));for(let i=0;i<=n;i++){const u=i/60,x=(1-u)*(1-u)*540+2*u*(1-u)*560+u*u*300,y=(1-u)*(1-u)*1360+2*u*(1-u)*1150+u*u*1110;d+=(i?'L':'M')+x.toFixed(0)+' '+y.toFixed(0);}
      O+=`<path d="${d}" stroke="${CH}" stroke-width="16" fill="none" stroke-dasharray="26 20" stroke-linecap="round"/>`+(k>=1?`<g transform="translate(270 1040) scale(${eb(p(t,b+.8,b+1.1))})"><rect x="-120" y="-50" width="240" height="100" rx="20" fill="${RD}"/>${T(0,24,64,'#fff','404','middle',900)}</g>`:'');}
    cm=kf(t,[[a,0,0,1.0],[L(5),0,40,1.05]]);
  }
  else if(t<L(6)){
    const a=L(5),q2=S(5,2)-.05;
    if(t<q2){ /* ---- people scan his window, get nothing ---- */
      B=sky('dusk');A=SNOW(t,40);light=DUSK;Gd=hughFront(560,1820,.95,t,{})+street(1820,0);
      const g=t>S(5,1)-.05;
      M=cust('c2',-60,980,1.15,{mouth:g?'frown':'o',brow:g?-14:-2,browY:-4,ex:12,ey:-6,tilt:g?6:2,lh:[100,560],rh:[300,250],rp:['phoneback',10,-30,0]})+cust('c4',330,1060,1.05,{mouth:g?'side':'o',brow:g?-12:0,ex:10,ey:-8,tilt:g?-6:-2,lh:[100,560],rh:[300,240],rp:['phoneback',10,-30,0]})+cust('c5',660,1120,1.0,{mouth:g?'frown':'o',brow:g?-12:0,ex:-8,ey:-8,tilt:4,lh:[100,240],rh:[300,560],lp:['phoneback',-10,-30,0]});
      if(g)O=huh(250,880,p(t,S(5,1),S(5,1)+.3),'?',RD)+huh(600,960,p(t,S(5,1)+.12,S(5,1)+.42),'?',RD)+huh(900,1020,p(t,S(5,1)+.24,S(5,1)+.54),'?',RD);
      else O=N(3,i=>{const u=p(t,a+.2+i*.15,a+.5+i*.15);return u>0&&u<1?`<rect x="${[240,600,880][i]-60}" y="${[900,980,1040][i]}" width="120" height="8" fill="${TQ}" opacity="${1-u}" transform="translate(0 ${-u*60})"/>`:'';});
      cm=kf(t,[[a,-60,40,1.06],[q2,40,40,1.0]]);
    }else{ /* ---- and order from The Big Cheese ---- */
      B=sky('dusk');A=SNOW(t,40);light=GOLDL;const u=p(t,q2,L(6));
      Gd=bcFront(560,1820,.95,t,{})+street(1820,0);
      M=cust('c2',lerp(-500,-40,eo(u)),980,1.15,{mouth:'grin',brow:4,ex:12,tilt:4,lh:[100,560],rh:[300,250],rp:['phoneback',10,-30,0]})+cust('c5',lerp(1300,640,eo(p(t,q2+.15,L(6)))),1120,1.0,{mouth:'grin',brow:4,ex:-8,tilt:-4,lh:[100,240],rh:[300,560],lp:['phoneback',-10,-30,0]});
      O=N(5,i=>{const v=p(t,q2+.3+i*.22,q2+1.1+i*.22);return v<=0||v>=1?'':`<g transform="translate(${[260,620,420,760,300][i]} ${600-eo(v)*120}) scale(${eb(p(v,0,.3))})" opacity="${1-p(v,.7,1)}"><rect x="-150" y="-40" width="300" height="80" rx="40" fill="${BC}"/>${T(0,14,36,BG,'Order placed','middle',800)}</g>`;});
      cm=kf(t,[[q2,0,20,1.08],[L(6),0,20,1.0]]);pop('nv',q2+.15,L(6)-.06);
    }
  }
  else if(t<L(7)){ /* ============ AND THEN IT GOT WORSE: the Big Cheese owner steps out with a sticker roll ============ */
    const a=L(6),u=p(t,a,L(7));B=sky('night')+stars(t,30)+moon(860,260);A=SNOW(t,40);shade='linear-gradient(rgba(6,8,30,.82),rgba(6,8,30,.4) 34%,rgba(6,8,30,.25))';
    Gd=bcFront(540,1900,1.0,t,{})+street(1900,1);
    M=`<path d="M${400} 1900 L${-200} 2100 L${1280} 2100 L${700} 1900Z" fill="#FFD36B" opacity=".25"/>`+G(380,900+(1-eo(u))*40,1.0,full('riv',{dy:br,eye:1,mouth:'grin',brow:-14,browY:6,ex:-10,ey:4,tilt:-6,lh:[60,560],rh:[330,380],P:{}}))+roll(720,1290,1.0);
    cm=kf(t,[[a,0,0,1.0],[L(7),0,-20,1.1]]);
    const k=eb(p(t,a+.02,a+.28));$('rh').style.opacity=1-p(t,L(7)-.12,L(7));$('rh').style.transform=`rotate(-3deg) scale(${1.4-.4*k})`;
  }
  else if(t<L(8)){
    const a=L(7),b=S(7,1)-.05;
    if(t<b){ /* ---- he pops over the road ---- */
      const u=p(t,a,b);B=sky('night')+stars(t,30);A=SNOW(t,44);shade=NITE;light=DUSK;
      Gd=hughFront(560,1700,.85,t,{})+street(1700,1);
      M=G(lerp(-500,380,eo(u)),760,1.05,full('riv',{dy:br,eye:1,mouth:'grin',brow:6,browY:-6,ex:10,ey:-2,tilt:4+Math.sin(t*9)*3,lh:[60,560],rh:[330,420],step:Math.sin(t*9)*.8}))+roll(lerp(-500,380,eo(u))+360,1240,.95);
      cm=kf(t,[[a,-60,0,1.0],[b,0,0,1.06]]);
    }else{ /* ---- and sticks his own code on Hugh's window ---- */
      const q=b+.35,u=p(t,q,q+.35);B=sky('night');A=SNOW(t,40);shade=NITE;light=GOLDL;
      Gd=hughFront(700,2600,1.65,t,{sticker:u})+street(2600,1);
      const sl=t<q?lerp(1200,600,eo(p(t,b,q))):600;
      M=`<g transform="translate(${sl} 1240)">${thumb(0,0,1.8,-90)}</g>`;
      const f=eb(p(t,q+.4,q+.7));if(f>0)O=`<g transform="translate(860 1460) scale(${f})">${face('hugh',130,{mouth:'bigo',brow:-18,browY:-14,eye:1.25},'#2C7457')}</g>`;
      cm=kf(t,[[b,0,0,1.0],[L(8),0,0,1.04]]);
    }
  }
  else if(t<L(9)){ /* ============ JUST HELPING, MATE ============ */
    const a=L(8),b=L(9),q=a+.4;B=sky('night');A=SNOW(t,40);shade=NITE;light=GOLDL;
    Gd=hughFront(820,2200,1.3,t,{sticker:1})+street(2200,1);
    M=riv(-60,820,1.45,{mouth:Math.sin(t*15)>-.1&&t<a+.85?'talk':'grin',brow:8,browY:-8,ex:12,ey:4,tilt:6,lh:[60,560],rh:[330,280]})+thumb(560,1080,1.4,-10+Math.sin(t*8)*6);
    O=bub(560,720,'Just helping, mate.',eb(p(t,a+.05,a+.35)),{s:68,bg:BG,c:BC});
    if(t>q){const u=eb(p(t,q,q+.3));O+=`<g transform="translate(790 ${1260+(1-u)*700}) rotate(6) scale(.5)">${phone(t,t<q+.5?scanUI(t,0,{inner:qr(-170,-170,340,{c:BC,bg:'#FFF6D8',seed:9}),col:BG}):bcPage(t),BC)}</g>`;}
    cm=kf(t,[[a,0,0,1.04],[b,20,0,1.0]]);stamp('st1',a+.5,b-.06);
  }
  else if(t<L(10)){
    const a=L(9),b=S(9,1)-.05;
    if(t<b){ /* ============ THAT NIGHT, HUGH SORTS IT: new code from the cubes ============ */
      B=full0('url(#gBack)')+`<g transform="translate(860 400)"><rect x="-130" y="-170" width="260" height="340" fill="#0D1640"/>${moon(0,-30).replace(/r="190"/,'r="90"')}</g>`;shade=NITE;light='radial-gradient(ellipse 520px 520px at 50% 62%,rgba(140,250,240,.34),rgba(69,217,209,0) 72%)';
      const j=Math.sin(t*34)*7,k=p(t,a+.2,b-.1);
      M=hugh(160,560,1.55,{mouth:'flat',brow:-12,browY:-6,ex:0,ey:14,tilt:Math.sin(t*3)*2,lh:[150,560+j],rh:[250,560-j]})+laptop(540,1640,1.0,`${T(0,-405,36,'#1F5A43','New QR code','middle',800)}${qr(-120,-370,240,{cheese:1,k:k,seed:5,c:GRN,c2:GRND,bg:false})}${T(0,-70,30,'#1F5A43','hughscheese.co.uk/order','middle',800)}`)+`<rect x="-400" y="1700" width="1880" height="500" fill="#3A2A22"/>`;
      cm=kf(t,[[a,0,20,1.0],[b,0,40,1.08]]);
    }else{ /* ---- new codes, straight to a proper order page ---- */
      B=shopIn(t,{night:1});light=COOL;veil=.75;
      const q1=PS(21)-.05,tp=PN(21)-.1;
      if(t<q1){O=N(6,i=>{const u=eo(p(t,b+i*.07,b+i*.07+.4));return u<=0?'':G(lerp(540,[200,540,880,300,780,540][i],u),lerp(1900,[700,620,700,1120,1120,1300][i],u),.95*u,`<rect x="-150" y="-180" width="300" height="370" rx="12" fill="${CRM}" stroke="${TQ}" stroke-width="12"/>${T(0,-120,34,GRND,'Scan to order','middle',800,'Georgia')}${qr(-95,-80,190,{c:GRND,bg:false,seed:5})}`,`rotate(${[-8,2,10,-4,6,-2][i]})`);});}
      else{const sc=p(t,q1,q1+.6);O=`<g transform="translate(540 1060)">${phone(t,sc<1?scanUI(t,0,{seed:5,col:TQ}):orderPage(t,p(t,tp,tp+.25),{done:t>tp+.25}),'#FFF8EA')}${sc>=1?finger(lerp(300,0,eio(p(t,q1+.6,tp))),lerp(760,240,eio(p(t,q1+.6,tp))),t>tp&&t<tp+.12?1:0)+tap(t,tp,0,210):''}</g>`;
        if(t>tp+.25)O+=N(26,i=>{const v=p(t,tp+.25,tp+1.25),an=i*24*RAD;return `<rect x="${540+Math.cos(an)*v*(420+rnd(i)*260)}" y="${1270+Math.sin(an)*v*(480+rnd(i+5)*300)+v*v*260}" width="34" height="15" rx="7" fill="${[CH,'#FF8A94',TQ,'#fff'][i%4]}" opacity="${1-v}"/>`;});}
      cm=[0,0,1.04];
    }
  }
  else if(t<L(11)){ /* ============ NEXT MORNING, THE ORDERS WON'T STOP ============ */
    const a=L(10),b=L(11);B=shopIn(t,{});light=MORNL;
    M=hugh(-90,620,1.3,{mouth:'grin',brow:8,browY:-8,ex:-6,ey:-4,tilt:Math.sin(t*6)*4,lh:[60,250+Math.sin(t*10)*20],rh:[340,560]})+ctr(1560,t,{})+N(4,i=>{const u=eb(p(t,a+.4+i*.35,a+.65+i*.35));return u<=0?'':G(-20+i*150,1500-(i%2)*30,u,`<rect x="-70" y="-110" width="140" height="110" rx="8" fill="#C9A06A"/><path d="M-70 -60 H70 M0 -110 V0" stroke="${RD}" stroke-width="10"/><circle cx="0" cy="-110" r="14" fill="${RD}"/>`);});
    O=N(4,i=>{const q=a+.2+i*.42,u=eb(p(t,q,q+.25));return u<=0?'':notif(630,600+i*170,Math.max(0,u)*.95,'New order',['Cheese board for 4','Big board for 8','Stilton and crackers','Cheese board for 4'][i]);});
    cm=kf(t,[[a,-30,20,1.08],[b,20,20,1.0]]);
  }
  else if(t<L(12)){
    const a=L(11),q1=S(11,1)-.05,q2=S(11,2)-.05;
    if(t<q1){ /* ---- Hugh pops over the road ---- */
      const u=p(t,a,q1);B=sky('morn');A=SNOW(t,20);light=MORNL;Gd=bcFront(560,1700,.85,t,{})+street(1700,0);
      M=G(lerp(-500,360,eo(u)),760,1.05,full('hugh',{dy:br,eye:bl,mouth:'grin',brow:6,browY:-6,ex:10,ey:-2,tilt:4+Math.sin(t*9)*3,lh:[60,560],rh:[330,400],step:Math.sin(t*9)*.8}))+G(lerp(-500,360,eo(u))+360,1170,.5,`<rect x="-150" y="-180" width="300" height="370" rx="12" fill="${CRM}" stroke="${TQ}" stroke-width="12"/>${qr(-95,-80,190,{c:GRND,bg:false,seed:5})}`,'rotate(8)');
      cm=kf(t,[[a,-60,0,1.0],[q1,0,0,1.06]]);
    }else if(t<q2){ /* ---- with a sticker ---- */
      const u=p(t,q1+.15,q1+.5);B=sky('morn');light=MORNL;Gd=bcFront(760,2500,1.6,t,{mine:u})+street(2500,0);
      const f=eb(p(t,q1+.5,q1+.8));if(f>0)O=`<g transform="translate(860 1440) scale(${f})">${face('riv',130,{mouth:'bigo',brow:-18,browY:-14,eye:1.25},'#2B2F33')}</g>`;
      M=t<q1+.5?`<g transform="translate(${lerp(1200,560,eo(p(t,q1,q1+.3)))} 1280)">${G(0,0,1.8,`<path d="M-30 -10 Q-34 -70 -10 -74 Q8 -76 6 -30 H44 Q66 -30 62 -6 L54 40 Q50 60 30 60 H-30Z" fill="#F1C3A0"/><rect x="-62" y="-14" width="34" height="80" rx="10" fill="#2F6B4F"/>`,'rotate(-90)')}</g>`:'';
      cm=kf(t,[[q1,0,0,1.0],[q2,0,0,1.04]]);
    }else{ /* ---- just helping, mate ---- */
      B=sky('morn');light=MORNL;Gd=bcFront(820,2200,1.3,t,{mine:1})+street(2200,0);
      M=hugh(-60,820,1.45,{mouth:Math.sin(t*15)>-.1&&t<q2+.9?'talk':'grin',brow:8,browY:-8,ex:12,ey:4,tilt:6,lh:[60,560],rh:[330,280]})+G(560,1080,1.4,`<path d="M-30 -10 Q-34 -70 -10 -74 Q8 -76 6 -30 H44 Q66 -30 62 -6 L54 40 Q50 60 30 60 H-30Z" fill="#F1C3A0"/><rect x="-62" y="-14" width="34" height="80" rx="10" fill="#2F6B4F"/>`,`rotate(${-10+Math.sin(t*8)*6})`);
      O=bub(560,720,'Just helping, mate.',eb(p(t,q2+.05,q2+.35)),{s:68,bg:GRN,c:CRM});
      cm=kf(t,[[q2,0,0,1.04],[L(12),20,0,1.0]]);
    }
  }
  else{ /* ============ SCAN IT YOURSELF ============ */
    const a=L(12),b=S(12,1)-.05,u=eb(p(t,a+.1,a+.45));B=shopIn(t,{});light=WARM;
    M=hugh(lerp(240,-60,eio(p(t,a,a+.4))),720,1.55,{mouth:Math.sin(t*14)>-.1&&t<END-.25?'talk':'grin',brow:6,browY:-6,ex:t>a+.3?14:0,ey:t>a+.3?6:0,tilt:Math.sin(t*3)*3,lh:[80,560],rh:t>a+.3?[360,470]:[300,300+Math.sin(t*9)*12]})+ctr(1800,t,{bare:1});
    const ok=t>b+.45;
    if(u>0)O=`<g transform="translate(760 ${1180+(1-Math.min(1,u))*1100}) rotate(4) scale(.8)">${phone(t,ok?orderPage(t,0):scanUI(t,0,{seed:1,col:TQ}),'#FFF8EA')}${ok?'':tap(t,b+.3,0,400)}</g>`+(ok?`<g transform="translate(760 1640) scale(${eb(p(t,b+.45,b+.75))})"><circle r="70" fill="#2BA38A"/><path d="M-32 2 L-8 26 L36 -24" stroke="#fff" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>`:'');
    cm=kf(t,[[a,0,10,1.05],[b,0,10,1.0],[END+.3,0,10,1.06]]);
  }
  SET('sB',B);SET('sG',Gd);$('sM').innerHTML=M;$('sF').innerHTML=F;$('air').innerHTML=A;$('ov').innerHTML=O;
  $('light').style.background=light;$('shade').style.background=shade;$('veil').style.opacity=veil;
  ['lB','lG','lM','lF'].forEach((id,i)=>{const d=[ds[0],.7,ds[1],ds[2]][i];$(id).style.transform=`translate(${-cm[0]*d}px,${-cm[1]*d}px) scale(${1+(cm[2]-1)*d})`;});
  const ho=p(t,hO-.12,hO);$('HT').style.opacity=1-ho;
  if(ho<1){const h0=eo(p(t,0,.4));$('hk1').style.transform=`translateX(${(1-h0)*-26}px)`;$('hk2').style.transform=`rotate(${-2+Math.sin(t*5)*.8}deg) scale(${1.07-.07*eb(p(t,.1,.5))})`;}
  let w0='';WIPE.forEach((x,i)=>{w0+=cubeWipe(t-x,i);});SET('wipe',w0);
  setCap(t,CAP,hO+.02,END);
  const w=eio(p(t,END,END+.3));$('E').style.clipPath=`inset(${(1-w)*100}% 0 0 0)`;
  if(w>0){show($('ep'),p(t,END+.12,END+.2),0,.8+.2*eb(p(t,END+.12,END+.45)));const e2=eo(p(t,END+.35,END+.65));show($('ep2'),e2,(1-e2)*40);
    $('eS').innerHTML=`<clipPath id="ec"><rect x="0" y="-200" width="1080" height="774"/></clipPath><g clip-path="url(#ec)">${G(90,70,1.2,person('hugh',{dy:br,lh:[30,250+Math.sin(t*6)*14],rh:[330,480],mouth:'grin',brow:8,browY:-6,tilt:-3}))}${G(560,90,1.2,person('riv',{dy:-br,lh:[80,480],rh:[340,470],mouth:'side',brow:-8,ex:-10,tilt:4}))}<g transform="translate(540 440)">${qr(-60,-60,120,{c:GRND,bg:CRM,seed:5})}</g></g><rect x="90" y="574" width="900" height="8" rx="4" fill="#1AA6A0"/>`;
    const be=eo(p(t,END+.35,END+.7));show($('eS'),be,(1-be)*60);
    show($('elogo'),p(t,END+.5,END+.65),(1-eb(p(t,END+.5,END+.85)))*30);show($('e3'),p(t,END+.7,END+.8),0,.8+.2*eb(p(t,END+.7,END+1)));const e4=eo(p(t,END+.85,END+1.1));show($('e4'),e4,(1-e4)*20);}
};
document.fonts.ready.then(()=>render(0));render(0);
