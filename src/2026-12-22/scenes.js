/* 22 Dec: Vic fits burglar alarms, but his own website says Not secure. The giant padlock is the visual idea. */
const S=(i,j)=>SS[i][j||0], L=i=>SS[i][0]-0.06, END=S(13)-0.15;
const PE=(i,j)=>{const a=S(i,j),n=SS[i][(j||0)+1];return n===undefined?(SS[i+1]?SS[i+1][0]-.35:VEND):n-.3;};
const fr=(i,j,f)=>S(i,j)+(PE(i,j)-S(i,j))*f;
const PS=i=>PT[i][0], PN=i=>PT[i][1];
const c=(i,j,s,f)=>[(f?fr(i,j,f):S(i,j))-.05,s], cp=(i,s)=>[PS(i)-.05,s], R=s=>`<span class="r">${s}</span>`, Q=s=>`<span>${s}</span>`;
let CAP=[c(0,1,'He fits '+Q('burglar alarms.')),c(1,0,'Three days to Christmas,'),cp(3,"and the phone's "+R('dead quiet.')),c(2,0,'So he checks '+Q('his own website.')),c(2,1,R('Not secure.')),
c(3,0,'People see that,'),cp(7,"think it's "+R('a scam,')),cp(8,'and ring '+Q('Iron&nbsp;Gate&nbsp;Alarms')+' instead.'),c(4,0,''),
c(5,0,'His own mum '+R('gets the warning.')),c(5,1,"She thinks someone's "+R('pretending to be him.')),c(6,0,'So she books '+Q('Iron&nbsp;Gate.')),c(6,1,"They're fitting her alarm "+Q('right now.')),
c(7,0,`"Morning, ${Q('Vic."')}`),c(7,1,`"Your mum's ${R('very safe now."')}`),c(8,0,'That night, '+Q('he sorts it.')),c(8,1,Q('Padlock on,')),cp(18,Q('warning gone,')),cp(19,'and a big '+Q('book now')+' button.'),
c(9,0,'Next morning, the bookings '+Q('start rolling in.')),c(10,0,'Then at '+Q('three in the morning,')),cp(22,"his mum's new alarm "+R('goes off.')),c(10,1,R("And won't stop.")),
c(11,0,'Guess who '+Q('she rings.')),c(11,1,'Not '+R('Iron&nbsp;Gate.')),c(12,0,'Does your website say '+R('not secure?')),c(12,1,Q('Go and check.'))];
const hO=S(0,1)-.06,WIPE=[hO,L(1),L(3),L(5),L(8),L(9),L(10),L(12)];
const DUSK='radial-gradient(ellipse 900px 800px at 40% 60%,rgba(255,190,140,.22),rgba(255,190,140,0) 72%)',MORNL='radial-gradient(ellipse 900px 760px at 74% 30%,rgba(255,236,190,.42),rgba(255,214,160,0) 72%)',NITE='linear-gradient(rgba(8,10,40,.42),rgba(8,10,40,.2))',COOL='radial-gradient(ellipse 760px 700px at 50% 60%,rgba(120,240,232,.22),rgba(69,217,209,0) 72%)',WARMI='radial-gradient(ellipse 900px 900px at 30% 40%,rgba(255,220,160,.3),rgba(255,210,140,0) 72%)';
const ICE=(t,n)=>snow(t,1,n||40);
window.render=function(t){
  uid=0;const br=Math.sin(t*2.2)*4,bl=blinkAt(t,.4);
  ['nt','nm','nv','nc','nk','st1'].forEach(k=>$(k).style.opacity=0);$('nc').style.top='1440px';$('rh').style.opacity=0;
  let B='',Gd='',M='',F='',O='',A='',cm=[0,0,1],ds=[.4,1,1.6],light='none',shade='none',veil=0;$('lF').style.filter='blur(9px)';
  const pop=(id,a,b)=>{if(t>=a&&t<b)show($(id),win(t,a,b,.1),0,.6+.4*eb(p(t,a,a+.28)));};
  const stamp=(id,a,b)=>{if(t>=a&&t<b){const h=eb(p(t,a,a+.28));$(id).style.opacity=1-p(t,b-.1,b);$(id).style.transform=`rotate(-4deg) scale(${1.5-.5*h})`;}};
  const vic=(x,y,s,o)=>G(x,y,s,person('vic',Object.assign({dy:br,eye:bl},o)));
  const mum=(x,y,s,o)=>G(x,y,s,person('mum',Object.assign({dy:br,eye:blinkAt(t,1.3)},o)));
  const riv=(x,y,s,o)=>G(x,y,s,person('riv',Object.assign({dy:br,eye:blinkAt(t,2.1)},o)));
  if(t<hO){ /* ============ HOOK: up his ladder, his own site says Not secure ============ */
    const sh=Math.sin(t*44)*5*Math.max(.3,1-p(t,.4,1.0));
    B=sky('dusk')+stars(t,16)+house(-60,2120,t,{box:'vic',ring:.0,num:'9'});light=DUSK;A=ICE(t,34);
    Gd=ladder(820,2200,640,700);
    M=vic(-110,760,1.58,{mouth:'bigo',brow:-18,browY:-16,ex:14,ey:6,eye:1.25,tilt:-6+Math.sin(t*9)*2,lh:[60,560],rh:[300,470],rp:['drill',30,-10,-20]});
    const ui=site(t,true,{red:1});
    O=`<g transform="translate(${745+sh} 1300) rotate(${6+sh*.3}) scale(${.74+.015*Math.sin(t*7)})">${phone(t,ui,'#F6F4EF')}</g>`+padlock(790,850,.5,.75+.25*Math.sin(t*7),'red',t,{r:-8+Math.sin(t*5)*6});
    cm=kf(t,[[0,0,40,1.09],[hO,0,10,1.0]]);
  }
  else if(t<L(1)){ /* ============ HE FITS BURGLAR ALARMS ============ */
    const a=hO,k=p(t,a+.2,L(1)-.3),dr=Math.sin(t*60)*3*(k>0&&k<.7?1:0);B=sky('dusk')+stars(t,16)+house(-60,2050,t,{box:'vic',ring:0,num:'9',glow:k>.7?1:.3});light=DUSK;A=ICE(t,30);
        Gd=ladder(900,2120,760,640);M=G(640,600,1.0,full('vic',{dy:br,eye:bl,mouth:k>.7?'grin':'flat',brow:k>.7?6:-6,browY:-4,ex:-14,ey:-4,tilt:-4,lh:[-40+dr,400],rh:[300,560],lp:['drill',-10,0,180]}));
    O=k>.7?`<circle cx="540" cy="960" r="10" fill="none"/>`:'';
    cm=kf(t,[[a,20,-160,1.18],[L(1),20,40,1.0]]);pop('nt',a+.15,L(1)-.1);
  }
  else if(t<L(2)){ /* ============ THREE DAYS TO CHRISTMAS, DEAD QUIET ============ */
    const a=L(1),b=L(2),k=p(t,a,b),pile=eo(k);B=sky('night')+stars(t,30)+moon(860,300);A=ICE(t,60);light='radial-gradient(ellipse 700px 600px at 40% 70%,rgba(255,226,150,.2),rgba(255,210,140,0) 72%)';shade=NITE;
    Gd=house(-560,1620,t,{night:1,box:'vic',lit:1})+house(170,1620,t,{night:1,lit:1,num:'11',box:'vic'})+street(1620,1);
    M=van(-160,1760,1.0,'vic',t,{lights:1})+vic(380,760,1.4,{mouth:'flat',brow:-10,browY:4,ex:-4,ey:12,eye:bl*.8,tilt:-8,lh:[130,560],rh:[230,520],mid:['phoneback',190,500,0],P:{beanie:'#E5484D'}});$('nc').style.top='640px';
    O=`<g transform="translate(540 1500)">${N(3,i=>{const u=((t-a)*.7+i/3)%1;return `<text x="${-200+i*200}" y="${-u*200}" font-family="Inter" font-weight="800" font-size="${50+u*30}" fill="#fff" opacity="${(1-u)*.7}">z</text>`;}).replace(/z/g,'.')}</g>`;
    O='';
    cm=kf(t,[[a,-40,40,1.0],[b,20,60,1.1]]);pop('nc',a+.35,b-.08);
  }
  else if(t<L(3)){
    const a=L(2),b=S(2,1)-.05;
    if(t<b){ /* ---- he checks his own website ---- */
      B=sky('night')+stars(t,30);Gd=house(-300,1900,t,{night:1,box:'vic'});light=COOL;veil=.7;A=ICE(t,30);
      const u=eb(p(t,a,a+.35)),sc=p(t,a+.3,b);
      const ui=`<g transform="translate(0 ${-lerp(0,120,eio(sc))})">${site(t,true,{})}</g>`;
      O=`<g transform="translate(540 ${1060+(1-Math.min(1,u))*900}) scale(${.86+.14*u}) rotate(${-2+Math.sin(t*1.5)*.6})">${phone(t,ui,'#F6F4EF')}${finger(lerp(120,160,sc),lerp(300,120,eio(sc)),0)}</g>`;cm=[0,0,1.02];
    }else{ /* ---- NOT SECURE: the padlock jumps out of the address bar ---- */
      B=sky('night')+stars(t,30);light='radial-gradient(ellipse 700px 700px at 50% 44%,rgba(255,80,90,.32),rgba(255,80,90,0) 72%)';veil=.8;
      const z=eio(p(t,b-.1,b+.3)),po=eb(p(t,b+.25,b+.6)),sw=Math.sin((t-b)*7)*14*Math.exp(-(t-b-.4)*1.6)*(t>b+.4?1:0);
      O=`<g transform="translate(${540+lerp(0,275,z)} ${1060+lerp(0,674,z)}) scale(${lerp(1,2.75,z)})">${phone(t,site(t,true,{red:z>.5}),'#F6F4EF')}</g>`;
      if(po>0)O+=`<rect x="0" y="0" width="1080" height="1920" fill="#2A0A12" opacity="${.55*Math.min(1,po)}"/>`+padlock(540,1290,Math.max(.01,po)*1.1,1,'red',t,{r:sw,label:'Not secure'});
      cm=[0,0,1];
    }
  }
  else if(t<L(4)){
    const a=L(3),b=PS(8)-.12;
    if(t<b){ /* ---- the customers think it's a scam ---- */
      B=parlour(t,{night:1,nophoto:1});light=WARMI;
      const k=p(t,PS(7),b),sk=Math.sin(t*14)*8*k;
      M=armchair(-120,1060,1.05,'#3E7BC4')+armchair(430,1060,1.05,'#3E7BC4')+G(-20,760,1.15,person('c4',{mouth:k>0?'frown':'o',brow:-12,browY:-4,ex:12,ey:10,tilt:4+sk*.3,lh:[200,560],rh:[300,560]}))+G(480,740,1.15,person('c2',{mouth:k>0?'side':'o',brow:-14,browY:-6,ex:-12,ey:10,tilt:-4-sk*.3,lh:[60,560],rh:[160,560]}));
      M+=tablet(510,1500,1.25,-4,`<g transform="scale(.6) translate(0 280)">${site(t,true,{red:1})}</g>`);
      O=bub(560,860,'Is this a scam?',eb(p(t,a+.25,a+.55)),{s:56})+(k>0?bub(400,700,'Nope.',eb(p(t,PS(7)+.1,PS(7)+.35)),{s:56,bg:RD,c:'#fff'}):'');
      cm=kf(t,[[a,0,40,1.06],[b,0,30,1.0]]);
    }else{ /* ---- and ring Iron Gate ---- */
      B=sky('dusk')+house(-400,1850,t,{box:'iron',num:'40'});light=DUSK;
      const u=p(t,b,L(4));
      M=riv(380,700,1.45,{mouth:Math.sin(t*14)>0?'talk':'grin',brow:8,browY:-8,ex:-6,tilt:6,lh:[80,560],rh:[318,250],rp:['phoneear',0,-20,0]});
      O=N(5,i=>{const q=b+.1+i*.18,v=eb(p(t,q,q+.2));return v<=0?'':`<g transform="translate(${[180,880,140,900,520][i]} ${[760,700,1120,1080,600][i]}) scale(${v}) rotate(${Math.sin(t*30+i)*10})"><circle r="62" fill="${IG}"/><path d="M-24 -12 q0 -26 24 -26 q24 0 24 26 v20 l10 10 h-68 l10 -10Z M-8 22 a8 8 0 0 0 16 0" fill="${IK}"/></g>`;});
      cm=kf(t,[[b,0,20,1.08],[L(4),0,20,1.0]]);pop('nv',b+.15,L(4)-.06);
    }
  }
  else if(t<L(5)){ /* ============ AND THEN IT GOT WORSE: headlights at mum's house ============ */
    const a=L(4),u=p(t,a,L(5));B=sky('night')+stars(t,30)+moon(200,260);A=ICE(t,40);shade='linear-gradient(rgba(6,8,30,.82),rgba(6,8,30,.3) 34%,rgba(6,8,30,.2))';
    Gd=house(60,1700,t,{night:1,lit:.2,num:'7',wreath:1,door:'#7A2E4A'})+street(1700,1);
    const hx=lerp(1500,600,eo(u));M=`<path d="M${hx} 1640 L${hx-900} 1240 L${hx-900} 1900Z" fill="#FFF3C4" opacity=".35"/>`+van(hx,1830,.9,'iron',t,{roll:-u*3});
    cm=kf(t,[[a,0,0,1.0],[L(5),0,10,1.1]]);
    const k=eb(p(t,a+.02,a+.28));$('rh').style.opacity=1-p(t,L(5)-.12,L(5));$('rh').style.transform=`rotate(-3deg) scale(${1.4-.4*k})`;
  }
  else if(t<L(6)){
    const a=L(5),b=S(5,1)-.05;
    if(t<b){ /* ---- mum gets the warning ---- */
      B=parlour(t,{});light=WARMI;const g=p(t,a+.6,a+.9);
      M=armchair(-80,1000,1.25,'#2E8F86')+mum(60,620,1.55,{mouth:g>0?'bigo':'smile',brow:g>0?-18:4,browY:g>0?-14:0,ex:10,ey:14,eye:g>0?1.25:1,tilt:g>0?-6:4,lh:[170,560],rh:[270,560]})+tablet(470,1640,1.6,-6,`<g transform="scale(.6) translate(0 280)">${site(t,true,{red:g>0})}</g>`);
      cm=kf(t,[[a,0,30,1.0],[b,0,40,1.1]]);pop('nm',a+.2,b-.05);$('nm').style.top='1230px';
    }else{ /* ---- she thinks someone's pretending to be him ---- */
      B=parlour(t,{});light=WARMI;
      M=armchair(-80,1000,1.25,'#2E8F86')+mum(60,620,1.55,{mouth:'side',brow:-14,browY:-2,ex:16,ey:-4,eye:.7,tilt:8,lh:[110,450],rh:[270,560]});
      const u=eb(p(t,b+.05,b+.45)),wv=Math.sin(t*6)*12;
      const crook=`<g transform="rotate(${wv*.4} 200 900)">${person('c2',{P:{style:'fade',hair:'#2a1a12',glasses:false,jumper:false,top:'#1b1f22',topD:'#000',beanie:'#1b1f22',beanieD:'#000'},mouth:'grin',brow:-10,browY:8,ex:-8,lh:[100,560],rh:[330,170]})}<path d="M120 216 H280 V250 H120Z" fill="#111"/><circle cx="165" cy="236" r="12" fill="#fff"/><circle cx="235" cy="236" r="12" fill="#fff"/>${N(6,i=>`<rect x="50" y="${420+i*90}" width="300" height="40" fill="#fff" opacity=".9"/>`)}<path d="M330 170 V600" stroke="#8a5c34" stroke-width="12"/><g transform="translate(330 120)">${face('vic',95,{mouth:'grin',brow:6},'#FFE3D0')}</g></g>`;
      O=u>0?`<g transform="translate(700 760) scale(${u})"><circle cx="-250" cy="420" r="26" fill="#fff"/><circle cx="-300" cy="490" r="16" fill="#fff"/><ellipse rx="300" ry="290" fill="#fff"/><clipPath id="thk"><ellipse rx="282" ry="272"/></clipPath><g clip-path="url(#thk)"><rect x="-300" y="-300" width="600" height="600" fill="#2A3366"/>${G(-170,-210,.82,crook)}</g></g>`:'';
      cm=kf(t,[[b,0,40,1.1],[L(6),40,20,1.0]]);
    }
  }
  else if(t<L(7)){
    const a=L(6),b=S(6,1)-.05;
    if(t<b){ /* ---- she books Iron Gate ---- */
      B=sky('morn');light=MORNL;Gd=house(-120,1720,t,{num:'7',wreath:1,door:'#7A2E4A'})+street(1720,0);
      const u=p(t,a,b);M=van(lerp(1300,330,eo(u)),1860,.95,'iron',t,{roll:-u*4})+mum(30,1000,1.2,{mouth:'grin',brow:6,ex:14,tilt:-4,lh:[60,560],rh:[300,230],rp:['phoneear',0,-20,0],P:{}});
      cm=kf(t,[[a,40,0,1.05],[b,0,0,1.0]]);
    }else{ /* ---- they're fitting her alarm right now, and Vic pulls up ---- */
      const u=p(t,b,L(7)),dr=Math.sin(t*60)*3*(u<.6?1:0);B=sky('morn');light=MORNL;
      Gd=house(-80,1960,t,{num:'7',wreath:1,door:'#7A2E4A',box:u>.55?'iron':null,ring:0})+ladder(760,2060,640,880);
      M=G(480,560,1.0,full('riv',{dy:br,eye:bl,mouth:'grin',brow:6,ex:-14,ey:-2,tilt:-6,lh:[20+dr,300],rh:[260,560],lp:['drill',-10,0,180]}))+van(lerp(-1200,-420,eo(p(t,b+.3,b+1.0))),2040,1.0,'vic',t,{});
      F=G(-130,1060,1.3,person('vic',{mouth:'bigo',brow:-18,browY:-16,ex:16,ey:-12,eye:1.25,tilt:10,lh:[80,560],rh:[300,560]}));$('lF').style.filter='none';
      cm=kf(t,[[b,0,-40,1.0],[L(7),-40,60,1.08]]);
    }
  }
  else if(t<L(8)){
    const a=L(7),b=S(7,1)-.05;B=sky('morn');light=MORNL;
    if(t<b){ /* ---- morning, Vic ---- */
      Gd=house(-260,2400,t,{num:'7',box:'iron',ring:0,wreath:1,door:'#7A2E4A'});
      const wv=Math.sin(t*12)*30;M=ladder(820,2500,700,900)+riv(330,580,1.5,{mouth:Math.sin(t*15)>-.1?'talk':'grin',brow:8,browY:-8,ex:-8,ey:12,tilt:-8,lh:[60,560],rh:[340+wv*.3,180]});
      cm=kf(t,[[a,0,-30,1.08],[b,0,0,1.0]]);
    }else{ /* ---- your mum's very safe now ---- */
      Gd=house(-40,2150,t,{num:'7',box:'iron',ring:0,wreath:1,door:'#7A2E4A',mumWin:`<g>${G(110,-1180,.62,person('mum',{mouth:'grin',brow:6,ex:8,tilt:6,lh:[60,560],rh:[300,330],rp:['tea',0,-40,0]}))}</g>`});
      M=riv(560,900,1.1,{mouth:'grin',brow:8,browY:-8,ex:-14,ey:6,tilt:-8,lh:[60,560],rh:[330,300]})+G(-140,1180,1.4,person('vic',{mouth:'frown',brow:-16,browY:2,ex:16,ey:-10,eye:.8,tilt:8,lh:[80,560],rh:[300,560]}));
      cm=kf(t,[[b,0,0,1.0],[L(8),20,30,1.06]]);stamp('st1',fr(7,1,.55),L(8)-.08);
    }
  }
  else if(t<L(9)){
    const a=L(8),b=S(8,1)-.05;
    if(t<b){ /* ============ THAT NIGHT, HE SORTS IT ============ */
      B=sky('night')+stars(t,30)+moon(860,300);Gd=`<rect x="-400" y="1300" width="1880" height="900" fill="#3A2A22"/>`;light='radial-gradient(ellipse 520px 520px at 46% 70%,rgba(140,250,240,.34),rgba(69,217,209,0) 72%)';shade=NITE;
      const j=Math.sin(t*34)*7;M=vic(160,640,1.6,{mouth:'flat',brow:-12,browY:-6,ex:0,ey:14,tilt:Math.sin(t*3)*2,lh:[150,560+j],rh:[250,560-j]})+`<g transform="translate(540 1600)"><path d="M-330 -20 H330 L380 60 H-380Z" fill="#2A2F33"/><path d="M-300 -20 L-260 -420 H260 L300 -20Z" fill="#1C2124"/><path d="M-276 -40 L-240 -400 H240 L276 -40Z" fill="#E9FBF9"/>${T(0,-230,58,'#1AA6A0','vicsalarms','middle',900)}<rect x="-120" y="-180" width="240" height="20" rx="10" fill="#1AA6A0" opacity=".5"/><rect x="-120" y="-180" width="${240*p(t,a+.2,b)}" height="20" rx="10" fill="#1AA6A0"/></g>`+prop('tea',890,1560,0).replace('translate(890 1560)','translate(890 1560) scale(1.6)');
      cm=kf(t,[[a,0,20,1.0],[b,0,30,1.08]]);
    }else{ /* ---- padlock on, warning gone, big book now button ---- */
      B=sky('night')+stars(t,30);light=COOL;veil=.75;
      const q1=b+.12,lk=PS(17)+.32,q2=PS(18),q3=PS(19)+.3,cl0=p(t,q1,lk),tp=PN(19)-.05;
      const good=t>q2-.05,bt=p(t,q3,q3+.35);
      O=`<g transform="translate(540 ${t<q2?1500:1060}) scale(${t<q2?.0001:1})">${phone(t,site(t,!good,{k:bt,done:t>tp+.1}),'#F6F4EF')}${good?finger(lerp(300,30,eio(p(t,q3+.2,tp))),lerp(760,400,eio(p(t,q3+.2,tp))),t>tp&&t<tp+.12?1:0)+tap(t,tp,0,385):''}</g>`;
      if(t<q2){const sw=t<lk?Math.sin(t*9)*10:0;O=padlock(540,1060,1.35,1-eio(cl0),t<lk?'red':'tq',t,{r:sw,label:t<lk?'Not secure':'Secure'})+(t>lk?`<circle cx="540" cy="1060" r="${200+600*p(t,lk,lk+.4)}" fill="none" stroke="${TQ}" stroke-width="20" opacity="${1-p(t,lk,lk+.4)}"/>`:'');}
      else{const k=p(t,q2-.05,q2+.3);O+=k<1?padlock(lerp(540,290,eio(k)),lerp(1060,672,eio(k)),lerp(1.35,.06,eio(k)),0,'tq',t,{}):'';}
      if(t>q2&&t<q2+.7){const v=p(t,q2,q2+.7);O+=`<g transform="translate(${430-v*60} ${640-v*420}) rotate(${-v*25}) scale(${1+v*.4})" opacity="${1-v}"><rect x="-190" y="-50" width="380" height="100" rx="50" fill="${RD}"/>${T(0,18,50,'#fff','Not secure','middle',900)}</g>`;}
      if(t>tp+.1)O+=N(26,i=>{const v=p(t,tp+.1,tp+1.1),an=i*24*RAD;return `<rect x="${540+Math.cos(an)*v*(420+rnd(i)*260)}" y="${1450+Math.sin(an)*v*(480+rnd(i+5)*300)+v*v*260}" width="34" height="15" rx="7" fill="${['#FF6F91','#FFD94A','#45D9D1','#fff'][i%4]}" opacity="${1-v}"/>`;});
      cm=[0,0,1.05];
    }
  }
  else if(t<L(10)){ /* ============ NEXT MORNING: bookings, red boxes popping up down the street ============ */
    const a=L(9),b=L(10);B=sky('morn');light=MORNL;
    const bx=i=>t>a+.3+i*.42;
    Gd=house(-560,1700,t,{num:'3',box:bx(2)?'vic':null})+house(170,1700,t,{num:'5',box:bx(0)?'vic':null})+house(900,1700,t,{num:'7',box:bx(1)?'vic':null})+street(1700,0);
    M=van(-260,1850,.95,'vic',t,{})+vic(470,900,1.35,{mouth:'grin',brow:8,browY:-8,ex:-6,ey:-4,tilt:Math.sin(t*6)*4,lh:[60,250+Math.sin(t*10)*20],rh:[340,560],lp:['drill',0,0,-60]});
    O=N(4,i=>{const q=a+.25+i*.42,u=eb(p(t,q,q+.25));return u<=0?'':G(820,620+i*150,Math.max(0,u),`<rect x="-240" y="-60" width="420" height="120" rx="26" fill="#fff"/><rect x="-220" y="-40" width="80" height="80" rx="18" fill="${VR}"/><path d="M-196 6 q0 -26 16 -26 q16 0 16 26 v10 l8 6 h-48 l8 -6Z" fill="#fff"/>${T(-120,-6,32,'#1b1f22','New booking','start',800)}${T(-120,30,26,'#5c666d',['Fit an alarm','Two alarms','Front and back','Before Christmas'][i],'start',600)}`,'translate(-60 0)');});
    cm=kf(t,[[a,-30,20,1.08],[b,20,20,1.0]]);
  }
  else if(t<L(11)){
    const a=L(10),b=S(10,1)-.05,go=PN(22)-.5;
    if(t<b){ /* ============ 3AM: MUM'S NEW ALARM GOES OFF ============ */
      const r=t>go?1:0;B=sky('night')+stars(t,30)+moon(860,240);A=ICE(t,40);shade=r?`rgba(120,0,10,${.12+.1*Math.sin(t*18)})`:NITE;
      Gd=house(-560,1840,t,{night:1,lit:t>go+.5?1:0,num:'5'})+house(170,1840,t,{night:1,lit:t>go+.2?1:0,num:'7',wreath:1,door:'#7A2E4A',box:'iron',ring:r})+house(900,1840,t,{night:1,lit:t>go+.8?1:0,num:'9'})+street(1840,1);
      M='';cm=kf(t,[[a,0,-60,1.0],[go,80,-120,1.22],[b,100,-140,1.32]]);if(r)cm=[cm[0]+Math.sin(t*60)*6,cm[1],cm[2]];pop('nk',a+.1,b-.05);
    }else{ /* ---- and won't stop ---- */
      B=parlour(t,{night:1});shade=`rgba(140,0,14,${.15+.12*Math.sin(t*18)})`;
      const sh=Math.sin(t*40)*6;M=mum(60+sh,640,1.6,{mouth:'bigo',brow:-18,browY:-16,ex:0,ey:0,eye:.2,tilt:sh*.6,lh:[40,250],rh:[360,250],P:{coat:'#8E5BD0',cardigan:false,style:'messy'}})+bellbox(860,560,1.3,'iron',t,1);
      cm=kf(t,[[b,0,20,1.1],[L(11),0,20,1.0]]);
    }
  }
  else if(t<L(12)){
    const a=L(11),b=S(11,1)-.05;
    if(t<b){ /* ---- guess who she rings ---- */
      B=bedroom(t);shade=NITE;const u=eb(p(t,a+.1,a+.4));
      M=vic(-20,780,1.5,{mouth:'o',brow:-8,browY:6,ex:12,ey:10,eye:.55,tilt:6,lh:[100,560],rh:[330,430],P:{style:'messy',beanie:'#E5484D'}})+bed(1500);
      O=u>0?`<g transform="translate(790 1180) scale(${.62*u}) rotate(${Math.sin(t*50)*3})">${phone(t,`<rect x="-297" y="-512" width="594" height="1024" fill="#14324A"/><g transform="translate(0 -170)">${face('mum',150,{mouth:'bigo',brow:-14,eye:1.2})}</g>${T(0,90,72,'#fff','Mum','middle',900)}${T(0,150,36,'#9FC4DA','calling...','middle',600)}<circle cx="-150" cy="360" r="70" fill="${RD}"/><circle cx="150" cy="360" r="${70+8*Math.sin(t*10)}" fill="#2BA38A"/>`,'#14324A')}</g>`:'';
      cm=kf(t,[[a,0,20,1.0],[b,0,20,1.06]]);
    }else{ /* ---- not Iron Gate: Vic in his pyjamas silences it ---- */
      const q=b+.2,off=t>q;B=sky('night')+stars(t,30)+moon(200,260);A=ICE(t,40);shade=off?NITE:`rgba(120,0,10,${.12+.1*Math.sin(t*18)})`;
      Gd=house(-80,2000,t,{night:1,lit:1,num:'7',wreath:1,door:'#7A2E4A',box:'iron',ring:off?0:1,glow:off?0:1})+ladder(900,2100,780,700);
      M=G(640,520,1.0,full('vic',{dy:br,eye:bl,mouth:off?'grin':'flat',brow:off?6:-10,ex:-14,tilt:-6,lh:[-40,430],rh:[300,560],P:{work:false,top:'#5B7FC4',topD:'#3E5F9A',legs:'#5B7FC4'}}))+mum(-110,1180,1.35,{mouth:off?'grin':'o',brow:off?6:-10,ex:14,ey:-14,tilt:-6,lh:[60,560],rh:[300,330],rp:['tea',0,-40,0],P:{coat:'#8E5BD0',cardigan:false,style:'messy'}});
      if(off)M+=N(3,i=>{const v=p(t,q+i*.12,q+i*.12+.6);return v>0&&v<1?`<circle cx="520" cy="960" r="${60+v*360}" fill="none" stroke="#fff" stroke-width="10" opacity="${(1-v)*.6}"/>`:'';});
      cm=kf(t,[[b,0,-40,1.08],[L(12),0,-10,1.0]]);
    }
  }
  else{ /* ============ CHECK YOURS ============ */
    const a=L(12),b=S(12,1)-.05,u=eb(p(t,a+.1,a+.45));B=sky('morn');light=MORNL;Gd=house(-560,1760,t,{num:'9',box:'vic'})+house(170,1760,t,{num:'11',box:'vic'})+street(1760,0);
    M=van(-420,1900,.9,'vic',t,{})+vic(lerp(240,-60,eio(p(t,a,a+.4))),720,1.55,{mouth:Math.sin(t*14)>-.1&&t<END-.25?'talk':'grin',brow:6,browY:-6,ex:t>a+.3?14:0,ey:t>a+.3?6:0,tilt:Math.sin(t*3)*3,lh:[80,560],rh:t>a+.3?[360,470]:[300,300+Math.sin(t*9)*12]});
    if(u>0)O=`<g transform="translate(760 ${1180+(1-Math.min(1,u))*1100}) rotate(4) scale(.82)">${phone(t,site(t,t<b+.4,{red:t<b+.4,k:1}),'#F6F4EF')}${tap(t,b+.3,-60,-398)}</g>`;
    cm=kf(t,[[a,0,10,1.05],[b,0,10,1.0],[END+.3,0,10,1.06]]);
  }
  SET('sB',B);SET('sG',Gd);$('sM').innerHTML=M;$('sF').innerHTML=F;$('air').innerHTML=A;$('ov').innerHTML=O;
  $('light').style.background=light;$('shade').style.background=shade;$('veil').style.opacity=veil;
  ['lB','lG','lM','lF'].forEach((id,i)=>{const d=[ds[0],.7,ds[1],ds[2]][i];$(id).style.transform=`translate(${-cm[0]*d}px,${-cm[1]*d}px) scale(${1+(cm[2]-1)*d})`;});
  const ho=p(t,hO-.12,hO);$('HT').style.opacity=1-ho;
  if(ho<1){const h0=eo(p(t,0,.4));$('hk1').style.transform=`translateX(${(1-h0)*-26}px)`;$('hk2').style.transform=`rotate(${-2+Math.sin(t*5)*.8}deg) scale(${1.07-.07*eb(p(t,.1,.5))})`;}
  let w0='';WIPE.forEach((x,i)=>{w0+=shutter(t-x,i);});SET('wipe',w0);
  setCap(t,CAP,hO+.02,END);
  const w=eio(p(t,END,END+.3));$('E').style.clipPath=`inset(${(1-w)*100}% 0 0 0)`;
  if(w>0){show($('ep'),p(t,END+.12,END+.2),0,.8+.2*eb(p(t,END+.12,END+.45)));const e2=eo(p(t,END+.35,END+.65));show($('ep2'),e2,(1-e2)*40);
    $('eS').innerHTML=`<clipPath id="ec"><rect x="0" y="-200" width="1080" height="774"/></clipPath><g clip-path="url(#ec)">${G(90,70,1.2,person('vic',{dy:br,lh:[30,250+Math.sin(t*6)*14],rh:[330,480],mouth:'grin',brow:8,browY:-6,tilt:-3}))}${G(560,90,1.2,person('mum',{dy:-br,lh:[80,480],rh:[340,330],rp:['tea',0,-40,0],mouth:'grin',brow:6,ex:-10,tilt:4}))}${padlock(540,470,.32,0,'tq',t,{})}</g><rect x="90" y="574" width="900" height="8" rx="4" fill="#1AA6A0"/>`;
    const be=eo(p(t,END+.35,END+.7));show($('eS'),be,(1-be)*60);
    show($('elogo'),p(t,END+.5,END+.65),(1-eb(p(t,END+.5,END+.85)))*30);show($('e3'),p(t,END+.7,END+.8),0,.8+.2*eb(p(t,END+.7,END+1)));const e4=eo(p(t,END+.85,END+1.1));show($('e4'),e4,(1-e4)*20);}
};
document.fonts.ready.then(()=>render(0));render(0);
