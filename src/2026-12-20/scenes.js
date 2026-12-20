const S=(i,j)=>SS[i][j||0], L=i=>SS[i][0]-0.06, END=S(15)-0.15;
const c=(i,j,s)=>[S(i,j)-.05,s], R=s=>`<span class="r">${s}</span>`, Q=s=>`<span>${s}</span>`;
let CAP=[c(0,1,'He sweeps '+Q('chimneys.')),c(1,0,"It's December, his "+Q('busiest month.')),c(1,1,'And '+R("nobody's booked.")),c(2,0,'So he sends himself '+Q('an email, to test it.')),c(2,1,'And he '+Q('gets a reply.')),
c(3,0,`"I'm ${Q('on holiday!"')}`),c(3,1,`"Back ${Q('in June."')}`),c(4,0,'He came home '+Q('in June.')),c(4,1,'His email '+R('never did.')),c(5,0,"So every customer gets told "+R("he's at the beach.")),c(6,0,'And they all book '+R('Top&nbsp;Hat&nbsp;Sweeps')+' instead.'),c(7,0,''),
c(8,0,'A postcard '+Q('turns up.')),c(8,1,"It's from "+R('Top&nbsp;Hat.')),c(9,0,`"Lovely here, ${Q('Barney."')}`),c(9,1,`"${R('Your customers')} paid for it."`),c(10,0,'That night, he '+Q('switches it off.')),c(10,1,'And he puts up a proper '+Q('booking page.')),
c(11,0,"Next morning, the phone "+Q("won't stop.")),c(12,0,'And guess '+Q('whose customers')+' they are?'),c(12,1,R("Top Hat's.")),c(12,2,"He's "+R('still on the beach.')),c(13,0,'So Barney sends '+Q('a postcard back.')),c(13,1,`"${Q('Freezing here.')}"`),c(13,2,`"${Q('Fully booked.')}"`),c(14,0,'Have you been on holiday '+Q('this year?')),c(14,1,'Check '+Q('your auto reply.'))];
const hO=S(0,1)-.06,WIPE=[hO,L(1),L(5),L(7),L(10),L(11),S(13,1)-.06,L(14)];
const NIGHT='radial-gradient(ellipse 700px 620px at 72% 33%,rgba(170,205,255,.22),rgba(170,205,255,0) 72%)',HOT='radial-gradient(ellipse 900px 700px at 78% 22%,rgba(255,236,150,.42),rgba(255,220,120,0) 72%)',MORN='radial-gradient(ellipse 900px 760px at 74% 50%,rgba(255,214,160,.35),rgba(255,214,160,0) 72%)';
const beachB=(t,x,y,s)=>SKB+sun(t,x||800,y||560,s||1);
const bird=(t,x,y)=>`<path d="M${x} ${y} q22 ${-24+Math.sin(t*9)*12} 40 0 q22 ${-24+Math.sin(t*9)*12} 40 0" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/>`;
/* small beach pictures used inside phones and cards */
const miniHol=(t,s)=>`<g transform="scale(${s}) translate(-540 -960)">${SKB}${sun(t,830,600,.8)}${sea(t)}${sand(t)}${palm(t,120,1330,.9)}${G(330,760,.85,sit('hol',{dy:0,mouth:'grin',kick:.5+.5*Math.sin(t*3),lh:[30,470],rh:[360,330],rp:['cocktail',0,-20,6]}))}</g>`;
const TB={P:{bather:'#E5484D',tails:false,bare:true,skin:'#F0A585',skinD:'#D47E60'}};
const tomPic=t=>`<g transform="scale(1.0) translate(-540 -1080)">${SKB}${sun(t,860,900,.72)}${sea(t)}${sand(t)}${palm(t,60,1440,1)}${G(260,860,1.1,sit('tom',Object.assign({cv:'pDeckG'},TB,{mouth:'grin',lh:[30,300],rh:[370,330],rp:['cocktail',0,-20,6]})))}</g>`;
const mailCard=(x,y,s,txt)=>G(x,y,s,`<rect x="0" y="0" width="860" height="170" rx="36" fill="#000" opacity=".25" transform="translate(6 14)"/><rect width="860" height="170" rx="36" fill="#fff"/><circle cx="92" cy="85" r="54" fill="${RD}"/><rect x="60" y="62" width="64" height="46" rx="6" fill="#fff"/><path d="M60 66 L92 90 L124 66" stroke="${RD}" stroke-width="6" fill="none"/>${T(172,76,50,'#0B1830',"Barney's Chimneys")}${T(172,134,44,'#C23A22',txt||'Automatic reply','start',700)}`);
window.render=function(t){
  uid=0;const br=Math.sin(t*2.2)*4,bl=blinkAt(t,.4),shv=Math.sin(t*46)*3;
  ['nt','nv','nc','b1','b2','st1'].forEach(k=>$(k).style.opacity=0);$('rh').style.opacity=0;
  let B='',Gd='',M='',F='',O='',A='',cm=[0,0,1],ds=[.4,1,1.6],light='none',shade='none',veil=0;
  const pop=(id,a,b)=>{if(t>=a&&t<b)show($(id),win(t,a,b,.1),0,.6+.4*eb(p(t,a,a+.28)));};
  const stamp=(id,a,b)=>{if(t>=a&&t<b){const h=eb(p(t,a,a+.28));$(id).style.opacity=1-p(t,b-.1,b);$(id).style.transform=`rotate(-4deg) scale(${1.5-.5*h})`;}};
  const nightB=()=>SKN,frost=(x,y)=>N(3,i=>{const u=(t*.7+i/3)%1;return `<circle cx="${x+u*90}" cy="${y-u*40}" r="${12+u*34}" fill="#fff" opacity="${.35*(1-u)}"/>`;});
  if(t<hO){ /* ============ HOOK: one freezing roof, one man at work, one on holiday ============ */
    const hit=.5,bx=t<hit?lerp(760,352,p(t,-.1,hit)):lerp(352,-260,p(t,hit,1.15)),by=t<hit?lerp(700,836,Math.pow(p(t,-.1,hit),1.3)):836-Math.sin(p(t,hit,1.15)*2.2)*260+p(t,hit,1.15)*420,kn=t>hit?Math.exp(-(t-hit)*5):0;
    B=SKN;Gd=MRN+smoke(t,330,1260,.8)+smoke(t,-60,1230,.7);light=`radial-gradient(ellipse 560px 620px at 76% 52%,rgba(255,226,120,.46),rgba(255,200,90,0) 72%),${NIGHT}`;A=`<clipPath id="hs"><rect x="0" y="0" width="560" height="1920"/></clipPath><g clip-path="url(#hs)">${snow(t,1,80)}</g>`;
    Gd+=sun(t,950,800,.5)+palm(t,1000,1600,1.12,true);
    M=G(40+shv*.6,705+kn*36,1.45,person('bar',{dy:br,mouth:t>hit?'o':'frown',brow:t>hit?-16:-12,browY:-8,ex:t>hit?14:15,ey:0,eye:t>hit&&t<hit+.14?.1:1,tilt:kn*-16-3,P:{snowhat:0},rh:[322,420],rp:['rod',0,-60,7],lh:[70,470]}))+frost(250,1130);
    M+=G(560,800,.92,sit('hol',{dy:-br,mouth:'grin',brow:8,browY:-6,tilt:6+Math.sin(t*4)*3,kick:.5+.5*Math.sin(t*9),lh:[20,430],rh:[lerp(372,392,.5+.5*Math.sin(t*4)),300],rp:['cocktail',0,-22,8]}));
    M+=ballB(bx,by,74,t*420)+(t>hit&&t<hit+.22?N(8,i=>`<path d="M${352+Math.cos(i*45*RAD)*90} ${870+Math.sin(i*45*RAD)*90} l${Math.cos(i*45*RAD)*60} ${Math.sin(i*45*RAD)*60}" stroke="#FFC94A" stroke-width="13" stroke-linecap="round"/>`):'')+ridge(1585);
    cm=kf(t,[[0,0,20,1.09],[hO,0,40,1.0]]);
  }
  else if(t<L(1)){ /* ============ HE SWEEPS CHIMNEYS ============ */
    const a=hO,k=.5+.5*Math.sin((t-a)*11),y=lerp(0,150,k),bst=p(t,L(1)-.45,L(1)-.1);B=SKN;light=NIGHT;Gd=MRN+smoke(t,40,1250,.8);A=snow(t,.9);
    M=stack(770,1640,310,300,{pots:[]});M+=`<path d="M770 ${560+y} V1230" stroke="#8B5A32" stroke-width="28" stroke-linecap="round"/><path d="M764 ${564+y} V1230" stroke="#B98152" stroke-width="8"/><path d="M714 1340 L722 1226 H818 L826 1340Z" fill="#D9774E"/><path d="M770 1340 V1226 H818 L826 1340Z" fill="#000" opacity=".2"/><rect x="708" y="1206" width="124" height="32" rx="8" fill="#E88D63"/>`+N(9,i=>{const u=((t*1.5+i/9)%1);return `<circle cx="${770+(i%2?1:-1)*u*(120+i*10)}" cy="${1200-u*330}" r="${24+u*90}" fill="url(#gPuff)" opacity="${.9*(1-u)}"/>`;});
    M+=G(60,660+y*.2,1.6,person('bar',{dy:br+y*.05,mouth:'grin',brow:6,browY:-6,ex:12,ey:4,eye:bl,tilt:6,lh:[438,(1110+y*.6-660-y*.2)/1.6],rh:[444,(985+y*.6-660-y*.2)/1.6]}))+ridge(1600)+robin(170,1530,.95,t,{hop:16,hat:1});
    if(bst>0)M+=cloud(770,900,900,bst);
    cm=kf(t,[[a,60,-20,1.16],[L(1),10,10,1.03]]);pop('nt',a+.12,L(1)-.1);
  }
  else if(t<L(2)){
    const a=L(1),b=S(1,1)-.05;
    if(t<b){ /* ---- December: every chimney in town is smoking ---- */
      B=SKN+sleigh(lerp(1240,420,p(t,a,b)),lerp(690,520,p(t,a,b)),1.25);light=NIGHT;A=snow(t,1,70);
      Gd=MRN+[[-380+.75*270,1240],[-60+.75*270,1311],[260+.75*270,1272],[580+.75*270,1343],[900+.75*270,1304]].map(([x,y])=>smoke(t,x,y-185,1.3,'#B9C8DA',8)).join('');
      M=stack(180,1760,220,420,{pots:[-.25,.25]})+stack(820,1740,260,470,{pots:[-.28,0,.28]})+smoke(t,125,1250,1.5,'#D5DFEA',8)+smoke(t,235,1250,1.5,'#D5DFEA',8)+smoke(t,748,1170,1.7,'#D5DFEA',8)+smoke(t,820,1170,1.7,'#D5DFEA',8)+smoke(t,893,1170,1.7,'#D5DFEA',8)+ridge(1680);
      cm=kf(t,[[a,0,-120,1.0],[b,60,40,1.14]]);
    }else{ /* ---- nobody's booked ---- */
      const sn=p(t,b,L(2));B=SKN;Gd=MRN;light=NIGHT;A=snow(t,1,70);
      M=stack(830,1640,250,470,{pots:[0]})+G(90,640,1.55,person('bar',{dy:br+10,mouth:'flat',brow:-14,browY:2,ex:t<b+.7?6:14,ey:t<b+.7?14:-2,eye:bl*.85,tilt:-7,P:{snowhat:.15+sn*.7},lh:[150,520],lp:['phone',0,-10,-6],rh:[318,330]}))+ridge(1590)+robin(800,1010,1.0,t,{hop:0,hat:1,flip:1});
      M+=`<path d="M690 960 q60 -26 120 0" stroke="none" fill="none"/>`;cm=kf(t,[[b,0,20,1.0],[L(2),0,30,1.1]]);pop('nc',b+.25,L(2));
    }
  }
  else if(t<L(3)){
    const a=L(2),b=S(2,1)-.05;
    if(t<b){ /* ---- he emails himself ---- */
      const i=eo(p(t,a,a+.32)),sd=a+(b-a)*.62,fl=p(t,sd+.12,sd+.62);B=SKN;Gd=MRN;light='none';veil=.35;A=snow(t,.5);
      Gd+=G(-60,760,1.35,person('bar',{dy:br,mouth:'flat',brow:8,browY:-2,ex:14,ey:8,eye:bl,tilt:4,lh:[60,560],rh:[300,560]}));
      const tx='Hello? Anyone in?',ty=typed(tx,p(t,a+.3,sd-.15)),cur=Math.sin(t*16)>0?'|':'';
      O=`<g transform="translate(560 ${1010+(1-i)*1400}) rotate(${(1-i)*8+1.5+Math.sin(t)*.8}) scale(1.06)">${phone(t,`<rect x="-297" y="-512" width="594" height="170" fill="#17406B"/>${T(-250,-380,58,'#fff','New email')}${T(-250,-262,40,'#7b8894','To','start',700)}${T(-180,-262,44,'#0B1830',"Barney's Chimneys")}<path d="M-250 -226 H250" stroke="#D7DFE4" stroke-width="4"/>${T(-250,-156,40,'#7b8894','From','start',700)}${T(-130,-156,44,'#0B1830','Barney')}<path d="M-250 -120 H250" stroke="#D7DFE4" stroke-width="4"/>${T(-250,-20,58,'#0B1830',ty+cur)}<g transform="translate(0 380) scale(${t>=sd&&t<sd+.15?.93:1})"><rect x="-250" y="-70" width="500" height="140" rx="70" fill="${t>sd?'#0C7773':'#1AA6A0'}"/>${T(0,21,62,'#fff',t>sd+.1?'Sent':'Send','middle')}</g>${tap(t,sd,0,380)}`)}</g>`;
      if(fl>0&&fl<1)O+=G(lerp(560,1250,eio(fl)),lerp(1100,380,fl)-Math.sin(fl*3.14)*160,lerp(1.2,2.2,fl),prop('envelope',0,0,0),`rotate(${fl*-30})`);
      if(t<sd+.12&&t>sd-.02)O+='';cm=[0,0,1.04];
    }else{ /* ---- ping ---- */
      const o=eb(p(t,b+.12,b+.5)),ry=p(t,b+.12,b+.4);B=SKN;Gd=MRN;A=snow(t,.8);
      light=`radial-gradient(ellipse 720px 620px at 52% 70%,rgba(255,220,110,${.75*ry}),rgba(255,190,80,0) 74%)`;
      M=G(80,520,1.95,person('bar',{dy:br+shv*.4,mouth:t>b+.25?'bigo':'o',brow:-16,browY:-12,ex:0,ey:14,eye:t>b+.2?1.15:1,tilt:-3,lh:[90,620],rh:[310,620]}))+ridge(1640);
      M+=`<g transform="translate(545 1390)">${N(12,j=>`<path d="M-16 0 L0 -700 L16 0Z" fill="#FFE36A" opacity="${.4*ry}" transform="rotate(${-88+j*16+Math.sin(t*3)*5}) scale(1 ${ry})"/>`)}</g>`;
      M+=G(545,1440,2.5,prop('phoneback',0,0,Math.sin(t*50)*4*(1-p(t,b+.4,b+.7))))+`<circle cx="450" cy="1480" r="48" fill="#F2C4A2"/><circle cx="640" cy="1480" r="48" fill="#F2C4A2"/>`+N(22,j=>{const u=((t-b)*1.3+rnd(j))%1;return t>b+.2?`<circle cx="${545+(rnd(j+9)-.5)*900*u}" cy="${1340-u*760+u*u*500}" r="${6+rnd(j+4)*9}" fill="#FFD98A" opacity="${1-u}"/>`:'';});
      M+=ballB(545+o*330,1330-o*420+Math.sin(t*3)*14,70*o,t*200);
      cm=kf(t,[[b,0,0,1.0],[L(3),0,60,1.16]]);
    }
  }
  else if(t<L(5)){ /* ============ THE BEACH ============ */
    const a=L(3),b=S(3,1)-.05,d=L(4),e=S(4,1)-.05,mo=['JUNE','JULY','AUGUST','SEPTEMBER','OCTOBER','NOVEMBER','DECEMBER'];
    const mi=t<e?0:Math.min(6,Math.floor(p(t,e+.1,e+1.15)*6.99)),brn=t<e?0:p(t,e,e+1.15),SK={skin:mix('#F29A78','#E2432F',brn),skinD:mix('#D97856','#B02A1C',brn)};
    const spd=t<e?t:t+(t-e)*3;B=beachB(spd,820,620,1);Gd=sea(t)+bird(t,200+t*30%300,560)+sand(t)+palm(t,40,1480,1.25);light=HOT;
    F=`<g transform="translate(1120 120) rotate(${150+Math.sin(t*1.6)*4})"><path d="M0 0 Q250 -160 620 60 Q300 30 0 60Z" fill="#14653D"/><path d="M0 30 Q260 -40 560 240 Q260 110 0 90Z" fill="#1F8A54"/></g>`;
    const sl=t>=b&&t<d,chair=o=>G(245,640,1.28,sit('hol',Object.assign({dy:br,duck:1,kick:.5+.5*Math.sin(t*(t<d?7:3)),P:SK},o)));
    if(t<d){M=chair({mouth:sl&&t<b+.5?'flat':Math.sin(t*16)>0?'bigo':'grin',brow:8,browY:-8,tilt:Math.sin(t*5)*5,lh:sl?[20,470]:[-6,250+Math.sin(t*14)*22],rh:sl?[320,400]:[380,330],rp:['cocktail',0,-26,sl?-16:6]})+crab(900,1560,.9,t);
      const i=eb(p(t,a+.12,a+.42));if(t<b+.0)O=mailCard(70,lerp(200,400,i),.99*Math.min(1,i));else O=mailCard(70,400,.99);
      cm=t<b?kf(t,[[a,0,0,1.0],[a+.35,0,40,1.05],[b,0,60,1.08]]):kf(t,[[b,0,-40,1.3],[d,0,-60,1.38]]);if(t>=b)O=mailCard(70,400,.99);
    }else{const x=lerp(260,-620,p(t,d+.05,e+.1)),st=Math.sin(t*9);
      M=chair({mouth:t<e?'grin':'smile',brow:8,browY:-6,tilt:t<e?Math.sin(t*5)*4:3,lh:t<e?[-10,220+Math.sin(t*13)*30]:[20,470],rh:[380,330],rp:['cocktail',0,-26,6]});
      if(t<e)M+=G(x+60,700-Math.abs(st)*12,1.16,full('hol',{step:st,mouth:'smile',brow:4,browY:-4,ex:-12,tilt:-3,lh:[40,560],lp:['case',-10,20,0],rh:[330,560]}));
      else M+=crab(540,820-22,0,t)+(brn>.5?`<path d="M${-20} 520" />`:'');
      if(brn>=.3)M+=N(5,j=>{const u=(t*.8+j/5)%1;return `<path d="M${330+j*85} ${820-u*160} q20 -24 0 -48 q-20 -24 0 -48" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round" opacity="${.6*Math.sin(u*3.14)*brn}"/>`;});
      const fk=t<e?eb(p(t,d+.05,d+.35)):1,fp=t<e?0:(p(t,e+.1,e+1.15)*6.99)%1,ml=mo[mi];
      O=`<g transform="translate(760 ${t<e?560:560}) rotate(5) scale(${fk})"><rect x="-210" y="-150" width="420" height="330" rx="30" fill="#000" opacity=".28" transform="translate(8 16)"/><rect x="-210" y="-150" width="420" height="330" rx="30" fill="#fff"/><path d="M-210 -50 V-120 Q-210 -150 -180 -150 H180 Q210 -150 210 -120 V-50Z" fill="${RD}"/>${[-120,120].map(q=>`<rect x="${q-11}" y="-186" width="22" height="76" rx="11" fill="#8c979c"/>`).join('')}${T(0,84,ml.length>5?64:104,'#0B1830',ml,'middle',900)}${T(0,-78,44,'#fff',t<e?'Home':'Still here','middle')}${t>=e&&mi<6?`<g transform="translate(0 ${-50}) scale(1 ${1-fp})"><rect x="-210" y="0" width="420" height="230" fill="#F4EFE6" opacity="${fp<.6?.9:0}"/></g>`:''}</g>`;
      cm=t<e?kf(t,[[d,0,0,1.0],[e,0,0,1.02]]):kf(t,[[e,-40,20,1.06],[L(5),-50,-40,1.3]]);
    }
  }
  else if(t<L(6)){ /* ============ EVERY CUSTOMER GETS THE BEACH ============ */
    const a=L(5),D=L(6)-a;B=`<rect x="-400" y="-200" width="1880" height="2320" fill="#0B1C30"/>`+MRN;veil=0;A='';
    const pan=(i,w,bg,txt)=>{const q=a+.02+i*D*.16,u=eb(p(t,q,q+.32));if(t<q)return '';const id='pn'+i,y=585+i*352,fx=i%2?-1:1,m=t>q+D*.2;
      return `<g transform="translate(${510+(1-u)*fx*1100} ${y}) rotate(${(i%2?1:-1)*1.2})"><rect x="-440" y="-160" width="880" height="326" rx="44" fill="#000" opacity=".4" transform="translate(8 16)"/><clipPath id="${id}"><rect x="-440" y="-160" width="880" height="326" rx="44"/></clipPath><g clip-path="url(#${id})"><rect x="-440" y="-160" width="880" height="326" fill="${bg}"/>${N(12,j=>`<rect x="${-440+j*80}" y="-160" width="34" height="326" fill="#fff" opacity=".05"/>`)}<g transform="translate(${fx*330} 40)"><rect x="-110" y="-120" width="220" height="330" fill="url(#pBrick)"/><rect x="-130" y="-144" width="260" height="34" rx="8" fill="#F3E6CC"/><path d="M-70 200 V-20 Q0 -90 70 -20 V200Z" fill="#15171b"/></g>${N(6,j=>{const v=(t*.5+j/6)%1;return `<circle cx="${fx*(330-v*260)+Math.sin(j*2+t)*20}" cy="${90-v*190}" r="${34+v*60}" fill="#3A3F49" opacity="${.62*(1-v)}"/>`;})}${G(fx>0?-420:40,-190,.92,person(w,{dy:br+Math.sin(t*30+i)*3*(m?0:1),mouth:m?'o':'frown',brow:-14,browY:-8,ex:fx*12,ey:8,eye:blinkAt(t,i),tilt:fx*3,lh:fx>0?[120,470]:[90,330],rh:fx>0?[320,330]:[300,470],rp:fx>0?['phone',6,-30,8]:null,lp:fx>0?null:['phone',-6,-30,-8]}))}</g><rect x="-440" y="-160" width="880" height="326" rx="44" fill="none" stroke="#fff" stroke-width="9"/>`+
        (m?G(fx*118,-40,eb(p(t,q+D*.2,q+D*.2+.26)),`<path d="M-250 -80 Q-250 -112 -218 -112 H248 Q280 -112 280 -80 V66 Q280 98 248 98 H-218 Q-250 98 -250 66Z" fill="#fff"/><path d="${fx>0?'M-240 40 L-296 70 L-236 80Z':'M270 40 L326 70 L266 80Z'}" fill="#fff"/><g transform="translate(-160 -6)">${face('hol',74,{mouth:'grin',tilt:Math.sin(t*5+i)*6})}</g>${T(-66,-16,50,'#0B1830',"I'm on")}${T(-66,42,50,'#C23A22','holiday!')}`):'')+`</g>`;};
    O=pan(0,'c1','#4B2E5E')+pan(1,'c2','#2D5B52')+pan(2,'c3','#7A3F2C');cm=kf(t,[[a,0,0,1.1],[L(6),0,60,1.2]]);shade='rgba(5,12,26,.45)';
  }
  else if(t<L(7)){ /* ============ TOP HAT SWEEPS ============ */
    const a=L(6),D=L(7)-a,sg=eb(p(t,a+.35,a+.7));B=SKN;Gd=MRN+smoke(t,60,1260,.9);light=`radial-gradient(ellipse 620px 760px at 56% 56%,rgba(255,206,110,.34),rgba(255,190,80,0) 72%),${NIGHT}`;A=snow(t,.8);
    Gd+=G(60,1130,.5,person('bar',{dy:br,mouth:'frown',brow:-14,browY:-4,ex:16,ey:-4,P:{snowhat:.8},rh:[322,420],rp:['rod',0,-60,7],lh:[70,470]}));
    M=stack(910,1660,240,600,{pots:[0]})+stack(130,1700,210,330,{pots:[0]});
    M+=G(225,lerp(1500,690,eo(p(t,a,a+.36))),1.55,person('tom',{dy:br-Math.abs(Math.sin(t*6))*6,mouth:t>a+.5?'grin':'side',brow:10,browY:-6,ex:t>a+1?-14:4,ey:0,eye:bl,tilt:Math.sin(t*3)*4-2,lh:[20,330],lp:['phone',-4,-40,-8],rh:[392,430],rp:['rod',0,-60,6]}))+ridge(1620);
    O=N(5,i=>{const q=a+.5+i*D*.12,u=p(t,q,q+.9);if(u<=0)return '';const y=1370-i*8-u*(520+i*20),sd=i%2;return `<g transform="translate(${sd?850:215} ${y}) scale(${eb(p(t,q,q+.22))}) rotate(${sd?4:-4})" opacity="${1-p(u,.8,1)}"><rect x="-190" y="-52" width="380" height="104" rx="52" fill="#fff"/><circle cx="-132" cy="0" r="34" fill="#2E9E5B"/><path d="M-148 0 l12 13 l24 -26" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${T(-82,18,50,'#0B1830','Booked')}</g>`;});
    O+=`<g transform="translate(540 ${lerp(200,490,Math.min(1,sg))}) rotate(-2) scale(${.4+.6*sg})" opacity="${p(t,a+.35,a+.42)}"><rect x="-430" y="-74" width="860" height="150" rx="26" fill="#000" opacity=".35" transform="translate(8 16)"/><rect x="-430" y="-74" width="860" height="150" rx="26" fill="url(#gGold)"/><rect x="-412" y="-56" width="824" height="114" rx="16" fill="#1D2025"/>${T(0,30,86,'#FFD76A','TOP HAT SWEEPS','middle',900)}</g>`;
    cm=kf(t,[[a,0,60,1.12],[a+.5,0,0,1.0],[L(7),0,20,1.1]]);
  }
  else if(t<L(8)){ /* ============ RE-HOOK: something comes down the chimney ============ */
    const a=L(7),k=p(t,a,L(8)),z0=(t-a)*.55;
    O=`<rect width="1080" height="1920" fill="#06080c"/>`+[...Array(11)].map((_,i)=>{const d=((i/11)-z0%(1/11)+1)%1,r=lerp(1650,210,Math.pow(d,.42)),q=Math.max(0,1-Math.pow(d,.5));return [d,`<circle cx="540" cy="1000" r="${r}" fill="${mix('#2a1410','#8a4632',d*.9)}"/><circle cx="540" cy="1000" r="${r}" fill="none" stroke="#120806" stroke-width="${r*.04}"/>${N(22,j=>`<path d="M540 ${1000-r} V${1000-r*.8}" stroke="#120806" stroke-width="${r*.02}" transform="rotate(${j*360/22+(Math.round(i+z0*11))*8} 540 1000)"/>`)}`];}).sort((x,y)=>x[0]-y[0]).map(x=>x[1]).join('')+
      `<circle cx="540" cy="1000" r="205" fill="#17406B"/><circle cx="590" cy="950" r="60" fill="#EAF2FF"/><circle cx="540" cy="1000" r="430" fill="url(#gMoon)" opacity=".35"/>`+N(24,i=>{const u=((t-a)*.7+rnd(i))%1,q=i*2.4;return `<circle cx="${540+Math.cos(q)*u*u*800}" cy="${1000+Math.sin(q)*u*u*1100}" r="${4+u*14}" fill="#fff" opacity="${.8*u}"/>`;});
    const u=Math.pow(k,1.7);O+=`<g transform="translate(${540+Math.sin(t*4)*60*(1-u)} ${1000+u*190}) rotate(${-200+k*214}) scale(${lerp(.16,1.02,u)} ${lerp(.16,1.02,u)*(k<.8?Math.cos((1-k)*9)*.55+.45:1)})">${cardBack()}${T(-390,-60,62,'#0B1830','To Barney','start',700,HAND)}</g><path d="M0 0 H1080 V560 Q540 420 0 560Z" fill="url(#gTop)" opacity="0"/>`;
    $('rh').style.opacity=p(t,a,a+.06);$('rh').style.transform=`scale(${.7+.3*eb(p(t,a,a+.3))}) rotate(-2deg)`;$('rh').style.transformOrigin='0 50%';
  }
  else if(t<L(9)){ /* ============ THE POSTCARD ============ */
    const a=L(8),b=S(8,1)-.05;
    if(t<b){const u=eo(p(t,a,a+.4));B=`<rect x="-400" y="-200" width="1880" height="2320" fill="url(#pWall)"/><g transform="translate(800 1500)"><rect x="-300" y="-620" width="600" height="1300" fill="url(#pBrick)"/><rect x="-350" y="-690" width="700" height="80" rx="14" fill="#D9B58C"/><rect x="-350" y="-690" width="700" height="16" rx="8" fill="#F3DDBC"/><path d="M-190 900 V-260 Q0 -440 190 -260 V900Z" fill="#100c0c"/><circle cx="0" cy="60" r="330" fill="url(#gFire)"/></g>`;
      light='radial-gradient(ellipse 640px 700px at 76% 76%,rgba(255,160,70,.42),rgba(255,140,60,0) 72%)';shade='radial-gradient(ellipse 800px 1000px at 50% 56%,rgba(4,10,20,0) 40%,rgba(4,10,20,.6) 100%)';
      M=G(40,600,1.7,person('bar',{dy:br,mouth:'o',brow:-12,browY:-12,ex:lerp(16,8,u),ey:lerp(-8,14,u),eye:1,tilt:4,lh:[lerp(60,150,u),lerp(500,520,u)],rh:[lerp(380,352,u),lerp(300,540,u)]}));
      const cx=lerp(900,470,u),cy=lerp(900,1440,u)-Math.sin(u*3.14)*200;M+=G(cx,cy,.62,cardBack()+T(-390,-60,62,'#0B1830','To Barney','start',700,HAND),`rotate(${lerp(-60,-5,u)})`)+(u>.95?`<circle cx="200" cy="1500" r="42" fill="#F2C4A2"/><circle cx="742" cy="1480" r="42" fill="#F2C4A2"/>`:'')+N(8,i=>{const v=p(t,a-.1+i*.04,a+.8+i*.05),q=i*2.4;return v>0&&v<1?`<circle cx="${820+Math.cos(q)*v*260}" cy="${1330-v*380+Math.sin(q)*v*160}" r="${50+v*130}" fill="url(#gPuff)" opacity="${.85*(1-v)}"/>`:'';});
      cm=kf(t,[[a,20,0,1.06],[b,0,60,1.14]]);
    }else{const k=p(t,b,L(9)),fl=eio(p(t,b,b+.26)),z=lerp(1.02,1.06,k)+Math.pow(p(t,L(9)-.28,L(9)),2)*1.6;B=`<rect x="-400" y="-200" width="1880" height="2320" fill="url(#pWall)"/>`;shade='radial-gradient(ellipse 800px 900px at 50% 52%,rgba(4,10,20,.2) 30%,rgba(4,10,20,.75) 100%)';
      O=`<g transform="translate(540 1000) rotate(${lerp(-5,-2,k)}) scale(${Math.max(.02,Math.abs(Math.cos(fl*3.14)))*z} ${z})">${fl<.5?cardBack():card(tomPic(t),'Wish you were here',{fs:84,ty:-196,c:'#FFC94A'})}</g>`;}
  }
  else if(t<L(10)){ /* ============ TOP HAT IS ACTUALLY THERE ============ */
    const a=L(9),b=S(9,1)-.05;B=beachB(t,860,600,.9);light=HOT;Gd=sea(t)+sand(t)+palm(t,20,1500,1.2);
    F=`<g transform="translate(1150 60) rotate(${150+Math.sin(t*1.6)*4})"><path d="M0 0 Q250 -160 620 60 Q300 30 0 60Z" fill="#14653D"/></g>`;
    if(t<b){const ck=p(t,a+.5,a+.8),cn=eb(ck);
      M=G(-60,790,1.12,sit('tom',Object.assign({cv:'pDeckG',flip:'#E9B93F'},TB,{dy:br,kick:.5+.5*Math.sin(t*4),mouth:Math.sin(t*15)>0?'bigo':'grin',brow:10,browY:-6,ex:8,eye:bl,tilt:4,lh:[10,480],rh:[lerp(380,470,cn),lerp(420,330,cn)],rp:['cocktail',0,-26,lerp(0,12,cn)]})))+G(640,790,1.12,sit('hol',{dy:-br,duck:1,kick:.5+.5*Math.cos(t*4),mouth:'grin',tilt:-5,rh:[392,480],lh:[lerp(20,-28,cn),lerp(420,330,cn)],lp:['cocktail',0,-26,lerp(0,-12,cn)]}));
      if(ck>.5)M+=N(8,i=>{const u=p(t,a+.65,a+1.05);return `<path d="M${540+Math.cos(i*45*RAD)*(60+u*90)} ${1090+Math.sin(i*45*RAD)*(60+u*90)} l${Math.cos(i*45*RAD)*40} ${Math.sin(i*45*RAD)*40}" stroke="#fff" stroke-width="12" stroke-linecap="round" opacity="${1-u}"/>`;});
      cm=kf(t,[[a,0,-40,1.16],[a+.5,0,0,1.04],[b,0,10,1.1]]);pop('nv',a+.1,b);
    }else{M=G(110,640,1.95,sit('tom',Object.assign({cv:'pDeckG'},TB,{dy:br,mouth:Math.sin(t*15)>0&&t<b+1.3?'bigo':'side',brow:13,browY:-4,ex:-2,ey:0,eye:t>b+.75&&t<b+1?0.1:1,tilt:-4+Math.sin(t*3)*3,lh:[70,470],rh:[330,400+Math.sin(t*13)*14]})));
      M+=`<g transform="translate(${110+330*1.95} ${640+(394+Math.sin(t*13)*14)*1.95}) rotate(${12+Math.sin(t*13)*7})">${N(6,i=>`<g transform="rotate(${-38+i*15})"><rect x="-44" y="-250" width="88" height="190" rx="8" fill="${i%2?'#7BC98F':'#93D8A4'}" stroke="#2E8B50" stroke-width="5"/><circle cy="-160" r="24" fill="none" stroke="#2E8B50" stroke-width="6"/></g>`)}<circle r="50" fill="#F0A585"/></g>`;
      cm=kf(t,[[b,0,0,1.0],[L(10),-10,-30,1.1]]);stamp('st1',b+.6,L(10)-.02);}
  }
  else if(t<L(11)){ /* ============ THE FIX ============ */
    const a=L(10),b=S(10,1)-.05;B=`<rect x="-400" y="-200" width="1880" height="2320" fill="url(#pWall)"/><g transform="translate(900 1500)"><rect x="-300" y="-620" width="600" height="1300" fill="url(#pBrick)"/><path d="M-190 900 V-260 Q0 -440 190 -260 V900Z" fill="#100c0c"/><circle cx="0" cy="60" r="330" fill="url(#gFire)"/></g>`;veil=.45;
    light='radial-gradient(ellipse 640px 700px at 84% 76%,rgba(255,160,70,.35),rgba(255,140,60,0) 72%)';const i=eo(p(t,a,a+.3));
    if(t<b){const sw=a+(b-a)*.62,of=eio(p(t,sw,sw+.16)),dn=t>=sw+.08,fy=lerp(900,0,eo(p(t,a+.25,sw-.1)))+p(t,sw+.2,sw+.5)*900;
      O=`<g transform="translate(540 ${1010+(1-i)*1300}) scale(1.12)">${phone(t,`<clipPath id="pv"><rect x="-297" y="-512" width="594" height="600"/></clipPath><g clip-path="url(#pv)"><g transform="translate(0 -212)">${dn?`<g transform="scale(.56) translate(-540 -960)">${SKB}${sea(0)}${sand(0)}${palm(0,120,1330,.9)}${G(330,760,.85,sit('hol',{dy:0,mouth:'bigo',brow:-16,browY:-18,kick:.5,lh:[10,240],rh:[392,240]}))}</g>`:miniHol(t,.56)}</g><rect x="-297" y="-512" width="594" height="600" fill="#040A18" opacity="${dn?.74+.1*Math.sin(t*40)*(t<sw+.3?1:0):0}"/></g><rect x="-297" y="88" width="594" height="424" fill="#fff"/>${T(0,180,58,'#0B1830','Automatic reply','middle')}<rect x="-150" y="230" width="300" height="150" rx="75" fill="${mix('#2E9E5B','#B5BFC6',of)}"/><circle cx="${lerp(75,-75,of)}" cy="305" r="62" fill="#fff"/>${T(lerp(-70,72,of),326,56,'#fff',of>.5?'OFF':'ON','middle',900)}${tap(t,sw,lerp(75,-75,of),305)}`)}</g>`;
      O+=finger(lerp(624,456,of),1352+(1-i)*1300+fy*.0+lerp(700,0,eo(p(t,a+.25,sw-.1)))+p(t,sw+.22,sw+.5)*800,p(t,sw-.08,sw));cm=[0,0,1.04];
    }else{const q=b+(L(11)-b)*.5,ok=t>q+.12,dk=p(t,q-.5,q-.34);
      O=`<g transform="translate(540 1010) scale(${1.12*(.94+.06*eb(p(t,b,b+.25)))})">${phone(t,`<rect x="-297" y="-512" width="594" height="236" fill="#17406B"/>${G(-200,-372,.9,face('bar',66,{mouth:'grin'}))}${T(-112,-380,50,'#fff',"Barney's")}${T(-112,-326,50,'#45D9D1','Chimneys')}${T(-250,-196,56,'#0B1830','Pick a day')}${N(20,j=>{const x=-222+(j%5)*111,y=-110+Math.floor(j/5)*100,on=j===7&&dk>0,bk=[0,3,4,10,13].includes(j);return `<rect x="${x-46}" y="${y-42}" width="92" height="84" rx="20" fill="${on?'#1AA6A0':bk?'#E3E9ED':'#F1F7F8'}" transform="translate(0 0)"/>${T(x,y+16,44,on?'#fff':bk?'#B4BFC7':'#0B1830',String(j<11?j+21:j-10),'middle')}`;})}<g transform="translate(0 378) scale(${t>=q&&t<q+.14?.93:1})"><rect x="-250" y="-70" width="500" height="140" rx="70" fill="${ok?'#2E9E5B':'#E5484D'}"/>${T(0,21,60,'#fff',ok?'Booked!':'Book Barney','middle')}</g>${tap(t,q-.5,0,-10)}${tap(t,q,0,378)}`)}</g>`;cm=[0,0,1.04];}
  }
  else if(t<L(12)){ /* ============ THE PHONE WON'T STOP ============ */
    const a=L(11),bz=Math.sin(t*60)*5;B=SKD;Gd=MRD+smoke(t,60,1230,.9,'#fff')+smoke(t,700,1260,.8,'#fff');light=MORN;
    M=stack(880,1650,230,470,{pots:[0]})+G(120+bz*.4,650,1.55,person('bar',{dy:br-Math.abs(Math.sin(t*8))*8,mouth:t>a+.5?'grin':'bigo',brow:-8,browY:-12,ex:8,ey:6,eye:bl,tilt:Math.sin(t*7)*4,lh:[40,280+Math.sin(t*12)*20],rh:[322,430],rp:['phone',bz*.4,-30,bz]}))+ridge(1600,true)+robin(870,1000,1.0,t,{hop:40,hat:1,flip:1,v:9,open:Math.sin(t*18)>0});
    O=N(7,i=>{const q=a+.18+i*.19,u=eb(p(t,q,q+.25));if(t<q)return '';const y=[480,600,1330,1450,720,1210,1090][i],x=[620,300,330,700,700,250,790][i];return `<g transform="translate(${x} ${y+Math.sin(t*5+i)*8}) scale(${u*.96}) rotate(${(i%2?3:-3)})"><rect x="-230" y="-52" width="460" height="104" rx="52" fill="#000" opacity=".2" transform="translate(5 10)"/><rect x="-230" y="-52" width="460" height="104" rx="52" fill="#fff"/><circle cx="-172" r="34" fill="#1AA6A0"/><path d="M-188 0 l12 13 l24 -26" stroke="#fff" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${T(-120,16,46,'#0B1830','New booking')}</g>`;});
    cm=kf(t,[[a,0,20,1.1],[L(12),0,20,1.0]]);
  }
  else if(t<L(13)){ /* ============ WHOSE CUSTOMERS? ============ */
    const a=L(12),b=S(12,1)-.05,d=S(12,2)-.05;
    if(t<b){B=SKD;Gd=MRD+smoke(t,330,1200,.9,'#fff');light=MORN;A=snow(t,.7,30);
      M=['c1','c2','c3'].map((w,i)=>{const q=a+.05+i*.16,u=eb(p(t,q,q+.35));return G([-60,300,660][i],lerp(1700,[860,800,860][i],u),1.16,person(w,{dy:Math.sin(t*3+i)*5,mouth:'smile',ex:0,ey:0,eye:blinkAt(t,i),tilt:Math.sin(t*2.5+i*2)*4,P:{scarf:['#FFC94A','#E5484D','#45D9D1'][i],puffer:true},lh:[90,520],rh:[320,300+Math.sin(t*9+i)*16],rp:['phoneback',0,-40,6]}));}).join('')+`<path d="M-400 1580 Q300 1530 1480 1590 V2120 H-400Z" fill="#fff"/><path d="M-400 1580 Q300 1530 1480 1590" stroke="#D9E8F2" stroke-width="12" fill="none"/>`;
      cm=kf(t,[[a,0,0,1.0],[b,0,20,1.12]]);
    }else if(t<d){const u=eb(p(t,b,b+.25));B=SKD;Gd=MRD;light=MORN;veil=.5;
      O=`<g transform="translate(540 ${1000+(1-Math.min(1,u))*700}) rotate(-3) scale(${1.1*(.8+.2*u)})">${phone(t,`<clipPath id="pv2"><rect x="-297" y="-512" width="594" height="640"/></clipPath><g clip-path="url(#pv2)"><g transform="translate(0 -190) scale(.62) translate(0 0)">${tomPic(t)}</g></g><rect x="-297" y="128" width="594" height="400" fill="#fff"/>${T(0,222,54,'#0B1830','Top Hat Sweeps','middle')}${T(0,290,44,'#C23A22','Automatic reply','middle',700)}${T(0,392,66,'#0B1830',"I'm on holiday!",'middle',900)}`)}</g>`;cm=[0,0,1.06];
    }else{B=beachB(t,840,580,1);light=HOT;Gd=sea(t)+sand(t)+palm(t,20,1500,1.2);const z=p(t%1.6,0,1.6);
      M=G(250,690,1.35,sit('tom',{cv:'pDeckG',P:Object.assign({},TB.P,{skin:'#E2432F',skinD:'#B02A1C'}),dy:Math.sin(t*2)*8,kick:.5,mouth:Math.sin(t*2)>0?'bigo':'o',eye:.1,brow:-4,browY:4,tilt:15,lh:[10,600],rh:[390,600]}))+crab(602,668+Math.sin(t*2)*8,.85,t)+`<g transform="translate(870 1500) rotate(${Math.sin(t*50)*5})">${prop('phone',0,0,12)}</g>`+[-1,1].map(q=>`<path d="M${870+q*70} 1450 q${q*26} 50 0 100" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity="${Math.sin(t*20)>0?.95:.1}"/>`).join('');
      O=N(3,i=>{const u=((t-d)*.7+i/3)%1;return `<g opacity="${Math.sin(u*3.14)}">${T(760+u*150+i*10,960-u*250,60+u*70,'#fff','Z','start',900)}</g>`;});
      cm=kf(t,[[d,0,0,1.0],[L(13),0,-30,1.1]]);}
  }
  else if(t<L(14)){ /* ============ THE POSTCARD BACK ============ */
    const a=L(13),b=S(13,1)-.05,d=S(13,2)-.05;
    const roofPic=`<g transform="translate(-540 -1080)">${SKD}${MRD}${stack(850,1400,180,330,{pots:[0]})}${G(250,850,1.1,person('bar',{mouth:'grin',brow:6,browY:-6,tilt:3,P:{snowhat:.5},lh:[40,230],rh:[330,400],rp:['rod',0,-60,6]}))}${ridge(1320,true)}${snow(t,1,50)}</g>`;
    if(t<b){B=SKD;Gd=MRD+smoke(t,60,1230,.9,'#fff');light=MORN;A=snow(t,.8,34);const th=p(t,b-.5,b),u=eb(p(t,a+.1,a+.45));
      M=stack(920,1650,200,430,{pots:[0]})+G(70,650,1.6,person('bar',{dy:br,mouth:'grin',brow:8,browY:-6,ex:th>0?14:6,ey:th>0?-8:8,eye:bl,tilt:th*8-3,lh:[110,540],rh:[lerp(330,400,th),lerp(470,220,th)]}))+ridge(1620,true)+robin(200,1560,.9,t,{hop:20,hat:1});
      M+=`<g transform="translate(${lerp(600,1500,th*th)} ${lerp(1380,560,th)}) rotate(${th*220-4}) scale(${.64*u})">${card(roofPic,'',{})}</g>`+(th<.15?`<circle cx="598" cy="1480" r="0" fill="#F2C4A2"/>`:'');
      cm=kf(t,[[a,0,10,1.08],[b,20,0,1.0]]);
    }else{const cold=p(t,b+.1,d+.5);B=beachB(t,860,600,.9);Gd=sea(t)+sand(t)+palm(t,20,1500,1.2);light=`linear-gradient(rgba(150,200,255,${cold*.28}),rgba(150,200,255,${cold*.28}))`;
      if(t<d){const u=eb(p(t,b,b+.26));O=`<g transform="translate(540 ${1030+(1-Math.min(1,u))*300}) rotate(${-3+Math.sin(t*40)*.7}) scale(${1.04*(.7+.3*u)})">${card(roofPic,'Freezing here.',{fs:108,ty:-196})}</g><path d="M-60 2000 Q-40 1500 84 1230 M1140 2000 Q1120 1500 996 1210" stroke="#E2432F" stroke-width="112" fill="none" stroke-linecap="round"/><path d="M62 1200 h70 M60 1230 h74 M950 1184 h70 M946 1214 h74" stroke="#B02A1C" stroke-width="8" stroke-linecap="round"/>`+N(40,i=>{const q=((t-b)*.9+rnd(i))%1,an=rnd(i+30)*6.28;return `<circle cx="${540+Math.cos(an)*q*760}" cy="${1030+Math.sin(an)*q*900+q*q*200}" r="${6+rnd(i+60)*18}" fill="#fff" opacity="${q}"/>`;});veil=.2;cm=[0,0,1.06];
      }else{const sn=p(t,d,d+.8),j=Math.sin(t*52)*5;A=snow(t*1.3,1,90);
        M=`<path d="M-400 ${1500-sn*90} Q200 ${1430-sn*120} 760 ${1480-sn*100} T1480 ${1470-sn*90} V2120 H-400Z" fill="#fff" opacity="0"/>`+G(190+j,690,1.5,sit('tom',{cv:'pDeckG',P:Object.assign({},TB.P,{skin:mix('#E2432F','#7FB2E6',sn),skinD:mix('#B02A1C','#5C8CC0',sn)}),dy:0,kick:.5,mouth:'bigo',eye:1.15,brow:-18,browY:-14,ex:2,ey:8,tilt:j*.6,lh:[92,520],rh:[308,520]}))+`<path d="M${330+j} ${702} Q${490+j} ${640-sn*60} ${650+j} ${702} Q${490+j} 726 ${330+j} 702Z" fill="#fff" opacity="${sn}"/>`;
        M+=G(490+j,1440,.66,card(roofPic,'Fully booked.',{fs:128,ty:-160,c:'#45D9D1'}),'rotate(-4)')+`<circle cx="${205+j}" cy="1480" r="46" fill="${mix('#E2432F','#7FB2E6',sn)}"/><circle cx="${775+j}" cy="1460" r="46" fill="${mix('#E2432F','#7FB2E6',sn)}"/>`;
        F=`<path d="M-400 ${1900-sn*130} Q200 ${1800-sn*130} 760 ${1880-sn*130} T1480 ${1840-sn*130} V2220 H-400Z" fill="#fff"/>`;cm=kf(t,[[d,0,0,1.0],[L(14),0,40,1.1]]);}
    }
  }
  else{ /* ============ CHECK YOURS ============ */
    const a=L(14),b=S(14,1)-.05;B=SKD;Gd=MRD+smoke(t,60,1230,.9,'#fff');light=MORN;A=snow(t,.9,44);const u=eo(p(t,a+.25,a+.75)),j=Math.sin(t*48)*4;
    M=G(lerp(1250,600,u)+j,860,1.22,person('hol',{dy:br,mouth:'frown',brow:-16,browY:-8,tilt:-4+j*.5,P:{skin:mix('#F29A78','#9DB9DC',.6*u),skinD:'#7E9CC4',snowhat:0},lh:[250,470],rh:[150,480]}))+G(lerp(1540,970,u),1400,1.3,prop('case',0,0,0));
    M+=G(-10,640,1.6,person('bar',{dy:br,mouth:Math.sin(t*14)>-.1&&t<END-.25?'talk':'grin',brow:6,browY:-6,ex:t>a+.55&&t<b?15:0,ey:0,eye:bl,tilt:t>a+.55&&t<b?5:Math.sin(t*3)*3,lh:[70,500],rh:t>=b?[330,300+Math.sin(t*9)*10]:[300,520],rp:t>=b?['phone',8,-40,8]:null}))+ridge(1610,true)+robin(540,1535,.95,t,{hop:18,hat:1});
    cm=kf(t,[[a,0,10,1.05],[b,0,20,1.0],[END+.3,-20,10,1.1]]);pop('b2',a+.8,END);
  }
  SET('sB',B);SET('sG',Gd);$('sM').innerHTML=M;$('sF').innerHTML=F;$('air').innerHTML=A;$('ov').innerHTML=O;
  $('light').style.background=light;$('shade').style.background=shade;$('veil').style.opacity=veil;
  ['lB','lG','lM','lF'].forEach((id,i)=>{const d=[ds[0],.7,ds[1],ds[2]][i];$(id).style.transform=`translate(${-cm[0]*d}px,${-cm[1]*d}px) scale(${1+(cm[2]-1)*d})`;});
  const ho=p(t,hO-.12,hO);$('HT').style.opacity=1-ho;
  if(ho<1){const h0=eo(p(t,0,.4));$('hk1').style.transform=`translateX(${(1-h0)*-26}px)`;$('hk2').style.transform=`rotate(${-2+Math.sin(t*5)*.8}deg) scale(${1.07-.07*eb(p(t,.1,.5))})`;}
  let w0='';WIPE.forEach((x,i)=>{w0+=soot(t-x,i);});SET('wipe',w0);
  setCap(t,CAP,hO+.02,END);
  const w=eio(p(t,END,END+.3));$('E').style.clipPath=`inset(${(1-w)*100}% 0 0 0)`;
  if(w>0){show($('ep'),p(t,END+.12,END+.2),0,.8+.2*eb(p(t,END+.12,END+.45)));const e2=eo(p(t,END+.35,END+.65));show($('ep2'),e2,(1-e2)*40);
    $('eS').innerHTML=`<clipPath id="ec"><rect x="0" y="-200" width="1080" height="774"/></clipPath><g clip-path="url(#ec)">${G(80,70,1.2,person('bar',{dy:br,lh:[30,250+Math.sin(t*6)*14],rh:[330,420],mouth:'grin',brow:8,browY:-6,tilt:-3}))}${G(560,70,1.2,person('hol',{dy:-br,lh:[80,440],rh:[370,330],rp:['cocktail',0,-22,6],mouth:'grin',brow:6,browY:-6,tilt:4}))}${robin(540,505,.9,t,{hop:14,hat:1})}</g><rect x="90" y="574" width="900" height="8" rx="4" fill="#1AA6A0"/>`;
    const be=eo(p(t,END+.35,END+.7));show($('eS'),be,(1-be)*60);
    show($('elogo'),p(t,END+.5,END+.65),(1-eb(p(t,END+.5,END+.85)))*30);show($('e3'),p(t,END+.7,END+.8),0,.8+.2*eb(p(t,END+.7,END+1)));const e4=eo(p(t,END+.85,END+1.1));show($('e4'),e4,(1-e4)*20);}
};
document.fonts.ready.then(()=>render(0));render(0);
