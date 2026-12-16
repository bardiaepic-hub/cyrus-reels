/* 6 Dec: Nadia the nail tech (long hair, plum NADIA tunic), Kayla from Glam Lab (pink GLAM LAB polo, blonde bun), customers. Props: polish bottle, nail file, salon phone.
   5 Dec: Ray the locksmith, Jean, the Lockfast bloke. Based on earlier reels.
   Characters for the Grace florist reel (30 Nov): green apron, pink rival polo, bouquet and wreath props.
   Characters for the Sam cafe reel (29 Nov): hi-vis, hard hat, scrubs, coffee cups, polo text.
   Characters for the Priya salon reel (28 Nov), based on the Danny / Marcus person() code, plus long hair and coloured capes. */
/* Characters for the Danny garage reel (27 Nov), copied from the Marcus series (26 Nov) with overalls, a bun, glasses.
   Characters for the Marcus barber series (26 Nov). Based on person() from 23-25 Nov,
   plus new hair (messy, fade, neat), a barber apron, a cutting cape and clippers. */
/* Characters for the Kev electrician reel (1 Dec): navy KEV polo, yellow Bright Spark polo, Mrs Green, screwdriver prop. */
/* Characters for the Lucia restaurant reel (2 Dec): Lucia in a red apron, Rocco from next door in a green ROCCO'S polo with a moustache, diners. */
/* Characters for the Becky dog groomer reel (3 Dec): Becky in a purple apron, Gav from Pampered Paws next door in a pink PP polo, Mrs Hughes, and Biscuit the dog (dog()). */
/* Characters for the Del chippy reel (4 Dec): Del in chippy whites with a paper hat and blue apron, Barry from the Golden Fryer in a gold GF polo, customers. Props: loaded chips tray, marker. */
/* 7 Dec: Frank the butcher (white coat, blue striped apron, straw boater, tache), the Prime Cuts bloke (black PRIME CUTS polo, gold text). Props: sausage links, turkey, paper bag. */
/* 8 Dec: Dev the car wash owner (blue DEV'S polo, beard), his mum Pat (grey bun, glasses, cardigan), the Sparkle Bros bloke (green SPARKLE polo, ginger). Props: sponge, bucket. car() draws a side-view car. */
/* 9 Dec: Jess the bike mechanic (auburn long hair, navy JESS polo), Pete her oldest regular (grey, glasses, tache, red cycling top, helmet), the Spoke & Chain bloke (orange S&C polo, beard). bike() draws a side-view bike. */
/* 11 Dec: Gaz the window cleaner (blue GAZ'S polo, red beanie, stubble), the Crystal Clear bloke (purple CRYSTAL polo, bald, beard). Props: squeegee. van() takes o.sub and o.url.
   10 Dec: Mo the plumber (green MO'S polo, beard), the Flow Fix bloke (blue FLOW FIX polo, ginger). Props: envelope. van() draws a side-view van. */
/* 12 Dec: Tash the pilates teacher (dark high ponytail, teal headband, sage TASH top), Bex from Core Club (blonde ponytail, lime CORE CLUB top),
   her nephew Ollie (messy hair, backpack), class members. New hair style 'pony', headband, backpack. Props: notepad, pen. */
/* 13 Dec: Col the Christmas tree seller (red quilted puffer, green bobble beanie, ginger beard), the Pine Palace bloke (purple PINE PALACE polo, gold text, neat hair, glasses),
   customers in winter colours. New: puffer quilting, scarf. Props: tree (a small netted tree carried under the arm), phoneear. */
/* 14 Dec: Mel the massage therapist (dark brown long hair, sage MEL tunic), her husband Steve (red Christmas jumper with a white zigzag band, beard),
   customers in winter colours. New: jumper pattern. Props: giftenv (red envelope with a gold bow), voucher (a small card). */
/* 15 Dec: Stan the toy shop owner (white hair and beard, glasses, cream shirt, green waistcoat, red bow tie), the Big Top Toys owner
   (red BIG TOP polo, black top hat with a gold band, dark long hair). New: waist (waistcoat), tophat, and robot() the tin chatbot, toys and train at the end of this file. */
/* 16 Dec: Nick, Santa for hire (white beard, round glasses): nick (classic suit), nickp (after the wash, pink trim), nickv (long johns and red braces).
   Santa Dave (crimson and gold suit, sunglasses, cotton wool beard on elastic): dave, davep (after the wash, all pink). Party guests g1 to g4 in paper crowns.
   New flags: santa (suit, belt, cuffs, hat), bigbeard, shades, crown, johns. New props: mush, nbook, sack. */
const PEOPLE={
 nick:{skin:'#F0C2A0',skinD:'#D49F7C',hair:'#F5F2EB',top:'#CC2A22',topD:'#9E1D17',trim:'#FFFFFF',trimD:'#DDE3E6',style:'bald',santa:true,bigbeard:'#F8F6F0',beardD:'#DAD8D0',glasses:true},
 nickp:{skin:'#F0C2A0',skinD:'#D49F7C',hair:'#F5F2EB',top:'#CC2A22',topD:'#9E1D17',trim:'#FF9CC4',trimD:'#E477A4',style:'bald',santa:true,bigbeard:'#F8F6F0',beardD:'#DAD8D0',glasses:true},
 nickv:{skin:'#F0C2A0',skinD:'#D49F7C',hair:'#E9E6DD',top:'#EFE6D2',topD:'#CDBF9F',style:'short',johns:true,bigbeard:'#F8F6F0',beardD:'#DAD8D0',glasses:true},
 dave:{skin:'#C98A5C',skinD:'#A86D43',hair:'#1c1410',top:'#8E1238',topD:'#670A27',trim:'#F2C654',trimD:'#CB9A2C',style:'bald',santa:true,bigbeard:'#F1EEE6',beardD:'#CFCBC0',fake:true,shades:true},
 davep:{skin:'#C98A5C',skinD:'#A86D43',hair:'#1c1410',top:'#FF8DBB',topD:'#DB5F92',trim:'#FFD3E3',trimD:'#F0A9C4',style:'bald',santa:true,bigbeard:'#FFDCE8',beardD:'#F0B3CA',fake:true,shades:true},
 g1:{skin:'#8A5A3C',skinD:'#704630',hair:'#1a120d',top:'#2E6FB8',topD:'#245a96',style:'short',crown:'#F2C230'},
 g2:{skin:'#F2CBB0',skinD:'#D8AA8C',hair:'#b5562a',top:'#1F8A70',topD:'#176a56',style:'long',crown:'#E5484D'},
 g3:{skin:'#C68B67',skinD:'#A8704F',hair:'#dcdce2',top:'#7A4E9E',topD:'#623e80',style:'bun',glasses:true,crown:'#45D9D1'},
 g4:{skin:'#E8B896',skinD:'#CC9A78',hair:'#2b1b12',top:'#D9822B',topD:'#b86a1f',style:'fade',crown:'#8BC34A'},
 stan:{skin:'#EDBE9C',skinD:'#D1A07E',hair:'#ECEBE6',top:'#F3EAD8',topD:'#cdbfa5',style:'short',waist:'#3E6B4F',waistD:'#2f533d',beard:true,glasses:true},
 bt:{skin:'#D9A27C',skinD:'#BD875F',hair:'#22150f',top:'#C62F2B',topD:'#9f2320',style:'long',polo:true,poloT:'BIG TOP',poloC:'#F2C75C',tophat:true},
 mel:{skin:'#E3B08A',skinD:'#C7926C',hair:'#3a2418',top:'#6E9C84',topD:'#5a826c',style:'long',polo:true,poloT:'MEL',poloC:'#e3efe7'},
 steve:{skin:'#D9A27C',skinD:'#BD875F',hair:'#4a3426',top:'#B8322A',topD:'#962820',style:'short',beard:true,jumper:true},
 col:{skin:'#EDBE9C',skinD:'#D1A07E',hair:'#B5562A',top:'#C8372D',topD:'#a32a22',style:'short',puffer:true,beanie:'#2F6B3A',beanieD:'#24552d',beard:true,scarf:'#F2C230'},
 pp:{skin:'#D9A47F',skinD:'#BD8762',hair:'#141414',top:'#5B2A86',topD:'#47206a',style:'neat',polo:true,poloT:'PINE PALACE',poloC:'#E9C46A',glasses:true},
 k1:{skin:'#8A5A3C',skinD:'#704630',hair:'#1a120d',top:'#2E6FB8',topD:'#245a96',style:'short',scarf:'#E5484D'},
 k2:{skin:'#F2CBB0',skinD:'#D8AA8C',hair:'#b5562a',top:'#7A5C9E',topD:'#634a82',style:'long',scarf:'#fff'},
 k3:{skin:'#C68B67',skinD:'#A8704F',hair:'#dcdce2',top:'#2E9E8F',topD:'#247d71',style:'bun',glasses:true,scarf:'#F2C230'},
 k4:{skin:'#E8B896',skinD:'#CC9A78',hair:'#2b1b12',top:'#D9822B',topD:'#b86a1f',style:'fade'},
 tash:{skin:'#D9A27C',skinD:'#BD875F',hair:'#2a1a14',top:'#5E8C78',topD:'#4a7161',style:'pony',band:'#45D9D1',polo:true,poloT:'TASH',poloC:'#cfe8dd'},
 bex:{skin:'#F0C6A8',skinD:'#D6A688',hair:'#E9C46A',top:'#9BD03A',topD:'#7fb02a',style:'pony',band:'#1b1f22',polo:true,poloT:'CORE CLUB',poloC:'#1b1f22'},
 ollie:{skin:'#D9A27C',skinD:'#BD875F',hair:'#3a2418',top:'#E0702E',topD:'#bf5c22',style:'messy',backpack:true},
 m1:{skin:'#8A5A3C',skinD:'#704630',hair:'#1a120d',top:'#C65D7B',topD:'#a84c66',style:'bun'},
 m2:{skin:'#F2CBB0',skinD:'#D8AA8C',hair:'#b5562a',top:'#3B6EA5',topD:'#2f5884',style:'long'},
 m3:{skin:'#B97A55',skinD:'#9c6240',hair:'#1d1410',top:'#7A5C9E',topD:'#634a82',style:'short'},
 m4:{skin:'#E8B896',skinD:'#CC9A78',hair:'#6b4a2e',top:'#2E9E8F',topD:'#247d71',style:'pony',band:'#E5484D'},
 m5:{skin:'#C68B67',skinD:'#A8704F',hair:'#dcdce2',top:'#E0A22E',topD:'#bf8622',style:'bun',glasses:true},

 gaz:{skin:'#EDBE9C',skinD:'#D1A07E',hair:'#6b4a2e',top:'#2E86C1',topD:'#246a9a',style:'short',polo:true,poloT:"GAZ'S",poloC:'#F2C230',beanie:'#E5484D',beanieD:'#c03a3f',stubble:true},
 cc:{skin:'#C98B66',skinD:'#AC7050',hair:'#2a1d17',top:'#7B4FB8',topD:'#623e94',style:'bald',polo:true,poloT:'CRYSTAL',poloC:'#d9c4ff',beard:true},
 mo:{skin:'#B07A57',skinD:'#946144',hair:'#1a1410',top:'#1F6E43',topD:'#185736',style:'short',polo:true,poloT:"MO'S",poloC:'#F2C230',beard:true},
 ff:{skin:'#F0C6A8',skinD:'#D6A688',hair:'#c0602a',top:'#1F7AE0',topD:'#1862b5',style:'neat',polo:true,poloT:'FLOW FIX',poloC:'#9fd0ff'},
 jess:{skin:'#F0C6A8',skinD:'#D6A688',hair:'#8a3b1e',top:'#2F4B7C',topD:'#243a61',style:'long',polo:true,poloT:'JESS',poloC:'#F2C230'},
 pete:{skin:'#E3B48F',skinD:'#C6966F',hair:'#d4d4da',top:'#C0392B',topD:'#9e2e22',style:'short',glasses:true,tache:true,helmet:true},
 snc:{skin:'#C98B66',skinD:'#AC7050',hair:'#1a1410',top:'#E07B24',topD:'#bf6418',style:'fade',polo:true,poloT:'S&C',poloC:'#7a3a0a',beard:true},
 dev:{skin:'#B98160',skinD:'#9C6646',hair:'#17110d',top:'#1E6FB8',topD:'#175a96',style:'fade',polo:true,poloT:"DEV'S",poloC:'#7cc6ff',beard:true},
 mum:{skin:'#C2896A',skinD:'#A56F52',hair:'#c9c5bf',top:'#7A4E9E',topD:'#623e80',style:'bun',glasses:true,cardigan:true},
 sb:{skin:'#F0C6A8',skinD:'#D6A688',hair:'#b5562a',top:'#2E9E5B',topD:'#247d48',style:'short',polo:true,poloT:'SPARKLE',poloC:'#bff0d2'},
 frank:{skin:'#E9B995',skinD:'#CC9A76',hair:'#8a7a6e',top:'#F4F4F4',topD:'#cfd5da',style:'short',stripe:true,boater:true,tache:true},
 pc:{skin:'#D9A47F',skinD:'#BD8762',hair:'#141414',top:'#17191B',topD:'#000',style:'neat',polo:true,poloT:'PRIME CUTS',poloC:'#C9A24A'},
 nadia:{skin:'#C68B67',skinD:'#A8704F',hair:'#1f1612',top:'#6B3A78',topD:'#552d60',style:'long',polo:true,poloT:'NADIA',poloC:'#E9A8C8'},
 kayla:{skin:'#F0C6A8',skinD:'#D6A688',hair:'#E9C46A',top:'#E0457B',topD:'#c23465',style:'bun',polo:true,poloT:'GLAM LAB',poloC:'#ff8fb5'},
 ray:{skin:'#E3B48F',skinD:'#C6966F',hair:'#4a3426',top:'#2D3E5C',topD:'#22304a',style:'short',polo:true,poloT:"RAY'S",poloC:'#F2C230',beard:true},
 jean:{skin:'#F2CBB0',skinD:'#D8AA8C',hair:'#dcdce2',top:'#B65A7A',topD:'#984863',style:'bun',glasses:true,cardigan:true},
 lf:{skin:'#C98B66',skinD:'#AC7050',hair:'#2a1d17',top:'#D94F3D',topD:'#b83f2f',style:'fade',polo:true,poloT:'LOCKFAST',poloC:'#9e2f22'},
 cust1:{skin:'#8A5A3C',skinD:'#704630',hair:'#1a120d',top:'#3B6EA5',topD:'#2f5884',style:'short'},
 cust2:{skin:'#E8B896',skinD:'#CC9A78',hair:'#2b1b12',top:'#5E8F5B',topD:'#4b7449',style:'long'},
 cust3:{skin:'#B97A55',skinD:'#9c6240',hair:'#1d1410',top:'#7A5C9E',topD:'#634a82',style:'fade'}
};
const MOUTH={
 smile:'<path d="M172 282 Q200 306 228 282" fill="none" stroke="#3a1f17" stroke-width="7" stroke-linecap="round"/>',
 grin:'<path d="M166 276 Q200 322 234 276 Z" fill="#3a1f17"/><path d="M174 279 Q200 288 226 279 L224 284 Q200 292 176 284Z" fill="#fff"/>',
 flat:'<path d="M180 290 L220 290" stroke="#3a1f17" stroke-width="7" stroke-linecap="round"/>',
 frown:'<path d="M176 298 Q200 280 224 298" fill="none" stroke="#3a1f17" stroke-width="7" stroke-linecap="round"/>',
 o:'<ellipse cx="200" cy="292" rx="12" ry="16" fill="#3a1f17"/>',
 bigo:'<ellipse cx="200" cy="296" rx="20" ry="26" fill="#3a1f17"/>',
 side:'<path d="M182 292 Q205 286 224 280" fill="none" stroke="#3a1f17" stroke-width="7" stroke-linecap="round"/>',
 talk:'<ellipse cx="200" cy="290" rx="16" ry="10" fill="#3a1f17"/>'
};
function prop(kind,x,y,rot){
  if(!kind)return '';
  let s='';
  if(kind==='phone')s=`<rect x="-34" y="-58" width="68" height="116" rx="12" fill="#15171a"/><rect x="-28" y="-50" width="56" height="100" rx="7" fill="#bfe6ff"/>`;
  if(kind==='nbook')s=NBOOK(.42);
  if(kind==='mush')s=MUSH(.62);
  if(kind==='sack')s=`<path d="M-30 -20 Q-150 60 -130 210 Q-60 290 60 260 Q140 190 70 60 Q40 0 20 -20Z" fill="#8A5A34"/><path d="M-30 -20 Q-10 -60 -40 -70 Q10 -90 40 -66 Q16 -50 20 -20Z" fill="#A06C42"/><path d="M-34 -16 L24 -16" stroke="#F2C654" stroke-width="12"/>`;
  if(kind==='phoneback')s=`<rect x="-34" y="-58" width="68" height="116" rx="12" fill="#15171a"/><circle cx="-14" cy="-40" r="8" fill="#333"/>`;
  if(kind==='phoneglow')s=`<rect x="-34" y="-58" width="68" height="116" rx="12" fill="#15171a"/><circle cx="0" cy="0" r="120" fill="#bfe6ff" opacity=".18"/>`;
  if(kind==='clippers')s=`<rect x="-16" y="-64" width="32" height="104" rx="14" fill="#2b2f33"/><rect x="-20" y="-74" width="40" height="18" rx="4" fill="#c7ccd0"/><rect x="-10" y="-30" width="20" height="8" rx="3" fill="#1AA6A0"/>`;
  if(kind==='wrench')s=`<g fill="#b9c0c6"><rect x="-9" y="-70" width="18" height="120" rx="7"/><path d="M-26 -96 a30 30 0 1 0 52 0 l-12 0 0 24 -28 0 0 -24 z"/></g>`;
  if(kind==='scissors')s=`<g fill="none" stroke="#c7ccd0" stroke-width="9" stroke-linecap="round"><path d="M-4 -10 L-30 -90"/><path d="M4 -10 L30 -90"/></g><circle cx="-12" cy="14" r="16" fill="none" stroke="#E3536F" stroke-width="8"/><circle cx="14" cy="14" r="16" fill="none" stroke="#E3536F" stroke-width="8"/>`;
  if(kind==='cupB'||kind==='cupS')s=`<path d="M-32 -56 L32 -56 L24 56 L-24 56 Z" fill="#fff"/><rect x="-37" y="-70" width="74" height="18" rx="7" fill="#3b2a20"/><path d="M-30 -18 L30 -18 L27 24 L-27 24 Z" fill="${kind==='cupB'?'#E0702E':'#3E8E6E'}"/><text x="0" y="14" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="24" fill="#fff">${kind==='cupB'?'BM':'S'}</text>`;
  if(kind==='broom')s=`<rect x="-6" y="-150" width="12" height="230" rx="6" fill="#9b7a55"/><path d="M-46 80 L46 80 L36 130 L-36 130 Z" fill="#3c3f44"/>`;
  if(kind==='bouquet')s=`<g><path d="M-10 90 L0 -10 L10 90" stroke="#4f7a3f" stroke-width="8" fill="none"/><path d="M-40 30 L0 120 L40 30 Z" fill="#F4EFE6" stroke="#d9d2c6" stroke-width="3"/>${[[-40,-40,'#E5484D'],[0,-62,'#F2C14E'],[40,-40,'#E37A9B'],[-22,-8,'#fff'],[22,-8,'#E5484D'],[-52,-6,'#9B6BD0'],[52,-6,'#F2C14E']].map(([a,b,c])=>`<circle cx="${a}" cy="${b}" r="24" fill="${c}"/><circle cx="${a}" cy="${b}" r="8" fill="#7a4a1a" opacity=".5"/>`).join('')}<path d="M-14 70 l14 10 l14 -10 l-4 18 l-20 0z" fill="#E5484D"/></g>`;
  if(kind==='wreath')s=`<circle r="52" fill="none" stroke="#2f5a34" stroke-width="30"/><circle r="52" fill="none" stroke="#4f7a3f" stroke-width="10" stroke-dasharray="6 10"/>${[0,1,2,3,4,5].map(i=>`<circle cx="${52*Math.cos(i*1.05)}" cy="${52*Math.sin(i*1.05)}" r="7" fill="#d0312d"/>`).join('')}<path d="M-20 44 L0 56 L20 44 L14 76 L0 62 L-14 76Z" fill="#d0312d"/>`;
  if(kind==='plate')s=`<ellipse rx="70" ry="22" fill="#fff" stroke="#ddd" stroke-width="4"/><ellipse cy="-8" rx="44" ry="18" fill="#E8A33D"/><path d="M-30 -10 q30 -16 60 0" stroke="#c0392b" stroke-width="8" fill="none"/><circle cx="-10" cy="-16" r="5" fill="#3f8f3f"/><circle cx="14" cy="-14" r="5" fill="#3f8f3f"/>`;
  if(kind==='glass')s=`<path d="M-22 -50 L22 -50 Q22 0 0 6 Q-22 0 -22 -50Z" fill="#8e1f3a" opacity=".85"/><rect x="-3" y="6" width="6" height="40" fill="#ddd"/><rect x="-18" y="44" width="36" height="6" rx="3" fill="#ddd"/>`;
  if(kind==='screwdriver')s=`<rect x="-5" y="-110" width="10" height="70" fill="#c7ccd0"/><rect x="-16" y="-44" width="32" height="84" rx="12" fill="#F2C230"/><rect x="-16" y="-10" width="32" height="10" fill="#1b1f22"/>`;
  if(kind==='chips'){let f='';[[-44,-62,-12],[-30,-74,-4],[-14,-80,6],[2,-76,-8],[18,-82,10],[32,-70,4],[46,-60,14],[-22,-58,16],[10,-60,-14],[38,-52,-6]].forEach(([a,b,r])=>{f+=`<rect x="${a-6}" y="${b}" width="13" height="64" rx="3" fill="#F2C14E" stroke="#d9a23a" stroke-width="2" transform="rotate(${r} ${a} ${b+40})"/>`;});
    s=`${f}<path d="M-50 -30 Q-30 -48 -10 -30 Q10 -50 30 -32 Q44 -44 54 -30" stroke="#F08A24" stroke-width="12" fill="none" stroke-linecap="round"/>${[[-30,-40,'#4f9a3f'],[6,-46,'#4f9a3f'],[36,-38,'#d0312d'],[-12,-34,'#d0312d']].map(([a,b,c])=>`<circle cx="${a}" cy="${b}" r="6" fill="${c}"/>`).join('')}<path d="M-64 -20 L64 -20 L50 44 L-50 44Z" fill="#fff" stroke="#d0312d" stroke-width="5"/><path d="M-58 4 L58 4" stroke="#d0312d" stroke-width="6"/>`;}
  if(kind==='keys')s=`<circle cx="0" cy="-30" r="22" fill="none" stroke="#9aa3a9" stroke-width="8"/>${[[-30,10,-20,'#D9A441'],[0,20,0,'#c7ccd0'],[30,10,20,'#D9A441']].map(([a,b,r,c])=>`<g transform="translate(${a} ${b}) rotate(${r})"><circle r="16" fill="${c}"/><circle r="5" fill="#fff"/><rect x="-5" y="12" width="10" height="56" fill="${c}"/><rect x="5" y="44" width="10" height="8" fill="${c}"/><rect x="5" y="58" width="8" height="8" fill="${c}"/></g>`).join('')}`;
  if(kind==='hamper')s=`<path d="M-70 -70 Q0 -150 70 -70" fill="none" stroke="#9b7a45" stroke-width="12"/><circle cx="-26" cy="-58" r="18" fill="#d0312d"/><rect x="2" y="-96" width="22" height="50" rx="6" fill="#2f5a34"/><circle cx="40" cy="-56" r="16" fill="#F2C14E"/><path d="M-80 -50 L80 -50 L66 50 L-66 50 Z" fill="#C8955A"/><path d="M-76 -22 L76 -22 M-72 10 L72 10 M-68 38 L68 38" stroke="#a87a44" stroke-width="6"/><path d="M-80 -50 L80 -50" stroke="#a87a44" stroke-width="10"/><path d="M-12 -50 L12 -50 L22 -30 L0 -40 L-22 -30Z" fill="#d0312d"/>`;
  if(kind==='tea')s=`<ellipse cy="40" rx="46" ry="10" fill="#fff" stroke="#ddd" stroke-width="3"/><path d="M-30 -20 L30 -20 L24 36 L-24 36Z" fill="#fff" stroke="#ddd" stroke-width="3"/><path d="M30 -6 Q52 -4 48 14 Q44 26 26 24" fill="none" stroke="#ddd" stroke-width="6"/><ellipse cy="-18" rx="28" ry="6" fill="#b9814a"/>`;
  if(kind==='landline')s=`<path d="M-50 -10 Q-56 -40 -30 -44 L30 -44 Q56 -40 50 -10 L40 -4 L-40 -4Z" fill="#E8E2D6" stroke="#c9c0b0" stroke-width="3"/>`;
  if(kind==='notepad')s=`<rect x="-46" y="-60" width="92" height="120" rx="8" fill="#FFF6C9" stroke="#d8c97a" stroke-width="4"/><path d="M-30 -30 L30 -30 M-30 -8 L24 -8 M-30 14 L30 14 M-30 36 L14 36" stroke="#7a8a9a" stroke-width="5"/><rect x="-46" y="-66" width="92" height="14" rx="5" fill="#9BD03A"/>`;
  if(kind==='pen')s=`<rect x="-7" y="-60" width="14" height="100" rx="6" fill="#1F5FA8"/><path d="M-7 40 L0 60 L7 40Z" fill="#1b1f22"/>`;
  if(kind==='marker')s=`<rect x="-11" y="-70" width="22" height="110" rx="8" fill="#1b1f22"/><path d="M-11 -70 L0 -96 L11 -70Z" fill="#E5484D"/><rect x="-11" y="10" width="22" height="12" fill="#E5484D"/>`;
  if(kind==='polish'||kind==='polishR'||kind==='polishT')s=`<rect x="-10" y="-74" width="20" height="40" rx="5" fill="#1b1f22"/><rect x="-26" y="-36" width="52" height="66" rx="14" fill="${kind==='polishR'?'#d0312d':kind==='polishT'?'#1AA6A0':'#E0457B'}"/><rect x="-16" y="-26" width="10" height="40" rx="5" fill="#fff" opacity=".35"/>`;
  if(kind==='file')s=`<rect x="-7" y="-80" width="14" height="120" rx="7" fill="#E9A8C8"/><rect x="-7" y="-80" width="14" height="60" rx="7" fill="#c9c3cc"/>`;
  if(kind==='links'){let l='';for(let i=0;i<5;i++)l+=`<ellipse cx="${-80+i*40}" cy="${Math.sin(i*1.3)*6}" rx="22" ry="13" fill="#C9785A" stroke="#9a5038" stroke-width="3"/>`;s=l;}
  if(kind==='turkey')s=`<ellipse cy="30" rx="96" ry="22" fill="#fff" stroke="#ddd" stroke-width="4"/><ellipse cy="0" rx="70" ry="46" fill="#C9822F"/><ellipse cx="-14" cy="-14" rx="40" ry="20" fill="#E3A24F" opacity=".7"/><path d="M58 -14 L96 -40" stroke="#C9822F" stroke-width="22" stroke-linecap="round"/><circle cx="98" cy="-42" r="9" fill="#fff"/><path d="M-58 -14 L-96 -40" stroke="#C9822F" stroke-width="22" stroke-linecap="round"/><circle cx="-98" cy="-42" r="9" fill="#fff"/>`;
  if(kind==='bag')s=`<path d="M-46 -60 L46 -60 L54 60 L-54 60 Z" fill="#D9B88A"/><path d="M-46 -60 L-36 -76 L36 -76 L46 -60" fill="#c7a273"/><text x="0" y="14" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="22" fill="#8E1B1B">FRANK'S</text>`;
  if(kind==='sponge')s=`<rect x="-46" y="-30" width="92" height="60" rx="18" fill="#F2C230"/><rect x="-46" y="-30" width="92" height="18" rx="9" fill="#3FA34D"/>${[[-24,8],[0,14],[22,4],[-8,-2],[30,18]].map(([a,b])=>`<circle cx="${a}" cy="${b}" r="5" fill="#d9a41c"/>`).join('')}<circle cx="-40" cy="-44" r="14" fill="#fff" opacity=".9"/><circle cx="-18" cy="-52" r="10" fill="#fff" opacity=".9"/>`;
  if(kind==='bucket')s=`<path d="M-54 -40 L54 -40 L42 60 L-42 60Z" fill="#E5484D"/><path d="M-54 -40 Q0 -110 54 -40" fill="none" stroke="#9aa3a9" stroke-width="6"/>${[[-30,-46,18],[0,-52,22],[28,-46,16]].map(([a,b,r])=>`<circle cx="${a}" cy="${b}" r="${r}" fill="#fff"/>`).join('')}`;
  if(kind==='envelope')s=`<rect x="-60" y="-40" width="120" height="80" rx="8" fill="#fff" stroke="#d5dadd" stroke-width="4"/><path d="M-60 -36 L0 8 L60 -36" fill="none" stroke="#c7ccd0" stroke-width="5"/>`;
  if(kind==='squeegee')s=`<rect x="-7" y="-30" width="14" height="110" rx="7" fill="#2b2f33"/><rect x="-66" y="-50" width="132" height="22" rx="8" fill="#1AA6A0"/><rect x="-68" y="-32" width="136" height="9" rx="4" fill="#1b1f22"/>`;
  if(kind==='tree')s=`<path d="M0 -150 L62 -40 L36 -40 L84 50 L54 50 L100 140 L-100 140 L-54 50 L-84 50 L-36 -40 L-62 -40Z" fill="#2F6B3A"/><path d="M-90 120 L90 -10 M-70 60 L60 -60 M-80 130 L80 40" stroke="#fff" stroke-opacity=".35" stroke-width="4"/><rect x="-12" y="140" width="24" height="40" fill="#6b4a2e"/>`;
  if(kind==='giftenv')s=`<rect x="-70" y="-46" width="140" height="92" rx="8" fill="#C8372D"/><path d="M-70 -42 L0 8 L70 -42" fill="none" stroke="#a32a22" stroke-width="5"/><path d="M-6 -46 L6 -46 L6 46 L-6 46Z" fill="#E9C46A"/><path d="M0 -30 C-30 -60 -46 -24 0 -30 C46 -24 30 -60 0 -30Z" fill="#E9C46A"/>`;
  if(kind==='voucher')s=`<rect x="-80" y="-50" width="160" height="100" rx="12" fill="#5E7D64"/><rect x="-80" y="-50" width="160" height="100" rx="12" fill="none" stroke="#E9C46A" stroke-width="5"/><text x="0" y="-6" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="24" fill="#fff">WILLOW SPA</text><text x="0" y="26" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="18" fill="#E9C46A">Gift voucher</text>`;
  if(kind==='cert')s=`<rect x="-120" y="-84" width="240" height="168" rx="8" fill="#D9A43A"/><rect x="-106" y="-70" width="212" height="140" fill="#FFF8E6"/><path d="M-70 -40 L70 -40 M-50 -16 L50 -16" stroke="#9f2320" stroke-width="9" stroke-linecap="round"/><circle cx="0" cy="32" r="20" fill="#E9B93F"/><path d="M-10 48 L-16 68 L0 60 L16 68 L10 48Z" fill="#C62F2B"/>`;
  if(kind==='bag2')s=`<path d="M-40 -40 L40 -40 L46 50 L-46 50Z" fill="#C62F2B"/><path d="M-12 -40 L12 -40 L14 50 L-14 50Z" fill="#FFF3DC"/><path d="M-20 -40 Q0 -84 20 -40" stroke="#7D1613" stroke-width="6" fill="none"/>`;
  if(kind==='driver')s=`<rect x="-5" y="-110" width="10" height="76" fill="#c7ccd0"/><rect x="-15" y="-40" width="30" height="78" rx="12" fill="#C8372D"/>`;
  if(kind==='phoneear')s=`<rect x="-30" y="-56" width="60" height="112" rx="12" fill="#15171a" transform="rotate(-20)"/>`;
  return `<g transform="translate(${x} ${y}) rotate(${rot||0})">${s}</g>`;
}
function hairBack(P){
  if(P.style==='pony')return `<path d="M262 150 C330 140 352 220 330 330 C320 380 296 420 286 440 C300 380 300 300 270 240 Z" fill="${P.hair}"/><circle cx="262" cy="140" r="30" fill="${P.hair}"/>`;
  if(P.style==='long')return `<path d="M94 240 C88 128 150 102 200 102 C250 102 312 128 306 240 L322 440 Q200 470 78 440 Z" fill="${P.hair}"/>`;
  if(P.style==='bun')return `<circle cx="200" cy="102" r="46" fill="${P.hair}"/><path d="M104 250 C96 150 150 118 200 118 C250 118 304 150 296 250 Z" fill="${P.hair}"/>`;
  if(P.style==='messy')return `<g>${[[110,170,46],[150,120,50],[200,104,52],[250,120,50],[290,170,46],[300,220,38],[100,220,38]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${P.hair}"/>`).join('')}</g>`;
  return '';
}
function hairFront(P){
  if(P.style==='pony')return `<path d="M108 214 C100 130 152 112 200 112 C252 112 300 130 292 214 C286 176 262 156 230 150 C200 162 150 160 120 182 C112 192 109 204 108 214Z" fill="${P.hair}"/>`+(P.band?`<path d="M110 186 C140 140 260 140 290 186" stroke="${P.band}" stroke-width="16" fill="none" stroke-linecap="round"/>`:'');
  if(P.style==='long')return `<path d="M104 236 C98 138 150 114 202 114 C256 114 302 138 296 236 C290 186 266 158 230 150 C204 172 150 176 122 192 C112 206 106 220 104 236Z" fill="${P.hair}"/><path d="M104 220 Q94 300 108 372 L130 372 Q118 296 126 222Z" fill="${P.hair}"/><path d="M296 220 Q306 300 292 372 L270 372 Q282 296 274 222Z" fill="${P.hair}"/>`;
  if(P.style==='bun')return `<path d="M108 220 C104 146 150 124 200 124 C250 124 296 146 292 220 C278 176 246 160 200 166 C156 160 122 176 108 220Z" fill="${P.hair}"/><path d="M200 128 C186 150 180 160 176 168" stroke="#77777b" stroke-width="5" fill="none"/>`;
  if(P.style==='messy')return `<g>${[[120,150,34],[160,118,36],[205,108,38],[248,122,34],[282,156,30],[176,150,22],[230,146,20]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${P.hair}"/>`).join('')}<path d="M168 96 q-14 -40 18 -54" stroke="${P.hair}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M250 104 q22 -34 52 -26" stroke="${P.hair}" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
  if(P.style==='fade')return `<path d="M112 210 C108 140 152 126 200 126 C248 126 292 140 288 210 C276 168 244 152 200 152 C156 152 124 168 112 210Z" fill="${P.hair}"/><path d="M108 214 L112 250 M292 214 L288 250" stroke="${P.hair}" stroke-width="10" opacity=".35"/>`;
  if(P.style==='short')return `<path d="M108 214 C100 132 152 112 200 112 C252 112 300 132 292 214 C282 172 250 150 206 154 C176 162 138 164 116 178 C110 190 108 200 108 214Z" fill="${P.hair}"/>`;
  if(P.style==='neat')return `<path d="M110 206 C104 130 150 110 202 110 C254 110 298 132 290 206 C284 166 262 144 236 140 C204 150 160 136 134 150 C120 164 112 184 110 206Z" fill="${P.hair}"/><path d="M134 150 C170 122 230 118 262 140" stroke="#3a2a22" stroke-width="5" fill="none" opacity=".6"/>`;
  return '';
}
function person(who,o){
  const P=PEOPLE[who];
  const e=Object.assign({brow:0,browY:0,eye:1,ex:0,ey:0,mouth:'smile',tilt:0,dy:0,lh:[150,470],rh:[250,470],lp:null,rp:null,mid:null,blush:.25,hairBounce:0},o);
  const blink=e.eye;
  let s=`<g transform="translate(0 ${e.dy})">`;
  s+=`<g transform="rotate(${e.tilt} 200 330) translate(0 ${e.hairBounce})">${hairBack(P)}</g>`;
  s+=`<path d="M50 600 C50 440 95 372 200 372 C305 372 350 440 350 600 Z" fill="${P.top}"/>`;
  s+=`<rect x="50" y="596" width="300" height="400" fill="${P.top}"/>`;
  if(P.style==='messy'&&who==='leo')s+=`<path d="M140 386 Q200 440 260 386" fill="none" stroke="${P.topD}" stroke-width="16"/><path d="M178 420 L172 520 M222 420 L228 520" stroke="#e8e8e8" stroke-width="7" stroke-linecap="round"/>`;
  if(P.shirt)s+=`<path d="M164 378 L200 430 L236 378" fill="#f4f4f4"/><path d="M200 430 L200 600" stroke="${P.topD}" stroke-width="5"/>`;
  if(P.overalls)s+=`<path d="M128 470 L272 470 L300 1000 L100 1000 Z" fill="#3E5F8A"/><path d="M140 470 L150 392 M260 470 L250 392" stroke="#3E5F8A" stroke-width="20"/><circle cx="150" cy="470" r="8" fill="#c7ccd0"/><circle cx="250" cy="470" r="8" fill="#c7ccd0"/><rect x="168" y="520" width="64" height="56" rx="6" fill="#33506f"/><ellipse cx="250" cy="640" rx="26" ry="14" fill="#1f2a36" opacity=".55"/><path d="M150 392 Q200 420 250 392" stroke="#d8d8d8" stroke-width="10" fill="none"/>`;
  if(P.puffer)s+=`<path d="M50 470 Q200 490 350 470 M50 560 Q200 580 350 560 M50 650 Q200 670 350 650 M50 740 Q200 760 350 740 M50 830 Q200 850 350 830" stroke="${P.topD}" stroke-width="8" fill="none"/><path d="M200 380 L200 1000" stroke="${P.topD}" stroke-width="6"/><path d="M150 376 Q200 360 250 376 L246 410 Q200 396 154 410Z" fill="${P.topD}"/>`;
  if(P.waist)s+=`<path d="M96 396 Q130 380 158 378 L200 500 L242 378 Q270 380 304 396 L312 1000 L88 1000Z" fill="${P.waist}"/><path d="M200 500 L200 1000" stroke="${P.waistD}" stroke-width="6"/><path d="M158 378 L200 500 L242 378" fill="none" stroke="${P.waistD}" stroke-width="7"/><circle cx="214" cy="540" r="8" fill="#E9C46A"/><circle cx="214" cy="600" r="8" fill="#E9C46A"/><circle cx="214" cy="660" r="8" fill="#E9C46A"/><path d="M120 560 L168 552" stroke="${P.waistD}" stroke-width="8" stroke-linecap="round"/>`;
  if(P.polo)s+=`<path d="M160 378 L200 420 L240 378" fill="${P.poloC||'#174887'}"/><path d="M178 378 L200 404 L222 378" fill="#fff"/><text x="${P.poloT&&P.poloT.length>3?255:210}" y="520" font-family="Inter,sans-serif" font-weight="800" font-size="30" fill="#fff" text-anchor="${P.poloT&&P.poloT.length>3?'middle':'start'}">${P.poloT||'PRO'}</text>`;
  if(P.jumper)s+=`<path d="M60 520 L340 520 L340 600 L60 600Z" fill="#F4EFE6"/><path d="M60 560 ${[...Array(14)].map((_,i)=>`L${80+i*20} ${i%2?540:580}`).join(' ')} L340 560" stroke="${P.top}" stroke-width="10" fill="none"/>${[[120,470],[200,455],[280,470],[160,660],[240,660]].map(([x,y])=>`<g transform="translate(${x} ${y})" stroke="#F4EFE6" stroke-width="6" stroke-linecap="round"><path d="M-14 0 L14 0 M0 -14 L0 14 M-10 -10 L10 10 M-10 10 L10 -10"/></g>`).join('')}<path d="M150 380 Q200 402 250 380" stroke="${P.topD}" stroke-width="14" fill="none"/>`;
  if(P.backpack)s+=`<path d="M128 400 Q118 520 126 620 M272 400 Q282 520 274 620" stroke="#3a3f45" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="126" cy="520" r="10" fill="#c7ccd0"/>`;
  if(P.cardigan)s+=`<path d="M170 380 L200 600 L230 380" fill="#f3e6d8"/><path d="M200 420 L200 1000" stroke="${P.topD}" stroke-width="6"/><circle cx="214" cy="470" r="7" fill="#f3e6d8"/><circle cx="214" cy="540" r="7" fill="#f3e6d8"/>`;
  if(P.apron)s+=`<path d="M120 440 L280 440 L300 1000 L100 1000 Z" fill="${P.apronC||'#1f2326'}"/><path d="M150 440 L170 380 M250 440 L230 380" stroke="${P.apronC||'#1f2326'}" stroke-width="12"/><rect x="170" y="500" width="60" height="70" rx="8" fill="${P.apronP||'#2c3136'}"/><rect x="186" y="490" width="8" height="40" fill="#c7ccd0"/>`;
  if(P.stripe)s+=`<path d="M120 440 L280 440 L300 1000 L100 1000 Z" fill="#fff"/><path d="M120 440 L280 440 L300 1000 L100 1000 Z" fill="url(#bstr)"/><defs><pattern id="bstr" width="36" height="10" patternUnits="userSpaceOnUse"><rect width="18" height="10" fill="#2D5E9E"/></pattern></defs><path d="M150 440 L170 380 M250 440 L230 380" stroke="#2D5E9E" stroke-width="12"/>`;
  if(P.cape)s+=`<path d="M30 430 Q200 360 370 430 L400 1000 L0 1000 Z" fill="${P.capeC||'#2E6F6B'}"/><path d="M150 392 Q200 410 250 392" stroke="#fff" stroke-width="10" fill="none"/>`;
  if(P.hivis)s+=`<path d="M96 430 L304 430 L320 1000 L80 1000 Z" fill="#E8F23A"/><path d="M160 380 L200 470 L240 380" fill="${P.top}"/><rect x="80" y="560" width="240" height="22" fill="#d8dde2"/><rect x="80" y="640" width="240" height="22" fill="#d8dde2"/><path d="M200 470 L200 1000" stroke="#c9d12f" stroke-width="6"/>`;
  if(P.vneck)s+=`<path d="M166 378 L200 440 L234 378" fill="${P.skinD}"/><rect x="236" y="470" width="50" height="10" rx="4" fill="#fff" opacity=".8"/>`;
  if(P.johns)s+=`<path d="M200 400 L200 1000" stroke="${P.topD}" stroke-width="5"/>${[450,520,590].map(y=>`<circle cx="200" cy="${y}" r="8" fill="#fff" stroke="${P.topD}" stroke-width="3"/>`).join('')}<path d="M120 400 Q128 560 116 700 M280 400 Q272 560 284 700" stroke="#CC2A22" stroke-width="26" fill="none"/><rect x="104" y="610" width="28" height="22" rx="5" fill="#E9C46A"/><rect x="268" y="610" width="28" height="22" rx="5" fill="#E9C46A"/><path d="M46 690 Q200 720 354 690 L356 1000 L44 1000Z" fill="#CC2A22"/>`;
  if(P.santa)s+=`<path d="M50 560 Q20 640 34 720 L366 720 Q380 640 350 560Z" fill="${P.top}"/><path d="M70 450 Q60 540 66 600 M330 450 Q340 540 334 600" stroke="${P.topD}" stroke-width="6" fill="none" opacity=".6"/><path d="M174 380 L226 380 L230 720 L170 720Z" fill="${P.trim}"/><path d="M174 420 q8 14 0 28 M226 470 q-8 14 0 28 M174 530 q8 14 0 28" stroke="${P.trimD}" stroke-width="6" fill="none"/><path d="M30 622 Q200 660 370 622 L372 676 Q200 714 28 676Z" fill="#17191B"/><rect x="158" y="628" width="84" height="72" rx="10" fill="#E9B93F"/><rect x="176" y="645" width="48" height="38" rx="5" fill="#17191B"/><path d="M28 706 Q200 744 372 706 L374 748 Q200 786 26 748Z" fill="${P.trim}"/><path d="M104 384 Q120 350 200 356 Q280 350 296 384 Q306 420 270 424 Q200 440 130 424 Q94 420 104 384Z" fill="${P.trim}"/>`;
  s+=`<rect x="176" y="300" width="48" height="80" rx="20" fill="${P.skinD}"/>`;
  if(P.waist)s+=`<path d="M200 388 L156 364 L156 412Z M200 388 L244 364 L244 412Z" fill="#C8372D"/><circle cx="200" cy="388" r="11" fill="#9e2a22"/>`;
  if(P.scarf)s+=`<path d="M140 366 Q200 398 260 366 L266 404 Q200 438 134 404Z" fill="${P.scarf}"/><path d="M232 396 L250 500 L218 504 L208 410Z" fill="${P.scarf}"/><path d="M222 470 L248 466 M224 484 L250 480" stroke="#000" stroke-opacity=".18" stroke-width="4"/>`;
  s+=`<g transform="rotate(${e.tilt} 200 330)">`;
  s+=`<circle cx="108" cy="244" r="17" fill="${P.skinD}"/><circle cx="292" cy="244" r="17" fill="${P.skinD}"/>`;
  s+=`<ellipse cx="200" cy="232" rx="92" ry="100" fill="${P.skin}"/>`;
  s+=`<g transform="translate(0 ${e.hairBounce})">${hairFront(P)}</g>`;
  if(P.paperhat)s+=`<path d="M110 196 L128 118 Q200 96 272 118 L290 196 Q200 176 110 196Z" fill="#fff" stroke="#d5dadd" stroke-width="4"/><path d="M118 168 Q200 150 282 168" stroke="#1F5FA8" stroke-width="8" fill="none"/>`;
  if(P.tophat)s+=`<ellipse cx="200" cy="142" rx="132" ry="22" fill="#17191B"/><path d="M128 140 L118 10 Q200 -8 282 10 L272 140 Q200 158 128 140Z" fill="#1F2225"/><path d="M126 108 Q200 126 274 108 L272 138 Q200 156 128 138Z" fill="#E9B93F"/><path d="M140 20 L146 100" stroke="#fff" stroke-width="10" opacity=".12" stroke-linecap="round"/><ellipse cx="200" cy="10" rx="82" ry="13" fill="#2b2f33"/>`;
  if(P.boater)s+=`<ellipse cx="200" cy="150" rx="140" ry="26" fill="#E8C97A"/><path d="M128 150 L136 86 Q200 74 264 86 L272 150 Z" fill="#F0D488"/><rect x="132" y="120" width="136" height="20" fill="#2D5E9E"/><ellipse cx="200" cy="86" rx="64" ry="10" fill="#E8C97A"/>`;
  if(P.helmet)s+=`<path d="M100 196 C96 96 304 96 300 196 Q200 170 100 196Z" fill="#F2C230"/><path d="M140 120 L150 186 M200 104 L200 176 M260 120 L250 186" stroke="#1b1f22" stroke-width="10" opacity=".55"/><path d="M118 200 L110 268 M282 200 L290 268" stroke="#1b1f22" stroke-width="5"/>`;
  if(P.hat)s+=`<path d="M106 196 C106 104 294 104 294 196 Z" fill="#F2C230"/><rect x="84" y="186" width="232" height="24" rx="12" fill="#DDA81C"/><rect x="190" y="112" width="20" height="80" rx="8" fill="#DDA81C"/>`;
  if(P.beanie)s+=`<path d="M104 204 C98 96 302 96 296 204 Z" fill="${P.beanie}"/><path d="M140 120 L146 196 M180 104 L182 196 M220 104 L218 196 M260 120 L254 196" stroke="${P.beanieD}" stroke-width="7" opacity=".6"/><rect x="92" y="176" width="216" height="40" rx="16" fill="${P.beanieD}"/><circle cx="200" cy="90" r="26" fill="#fff"/>`;
  if(P.stubble)s+=`<path d="M120 262 Q126 330 200 336 Q274 330 280 262 Q268 300 200 304 Q132 300 120 262Z" fill="${P.hair}" opacity=".28"/>`;
  if(P.beard)s+=`<path d="M118 252 Q122 336 200 342 Q278 336 282 252 Q270 300 200 306 Q130 300 118 252Z" fill="${P.hair}" opacity=".85"/>`;
  if(P.tache)s+=`<path d="M160 268 Q182 252 200 264 Q218 252 240 268 Q222 282 200 272 Q178 282 160 268Z" fill="${P.hair}"/>`;
  if(P.fake)s+=`<path d="M106 238 L128 286 M294 238 L272 286" stroke="#8d8577" stroke-width="5"/>`;
  if(P.bigbeard)s+=`<path d="M${P.fake?126:108} ${P.fake?272:240} Q96 340 126 386 Q142 418 168 420 Q184 450 200 452 Q216 450 232 420 Q258 418 274 386 Q304 340 ${P.fake?274:292} ${P.fake?272:240} Q276 274 240 264 Q200 250 160 264 Q124 274 ${P.fake?126:108} ${P.fake?272:240}Z" fill="${P.bigbeard}"/><path d="M140 340 q10 34 34 48 M260 340 q-10 34 -34 48 M200 356 q-4 36 2 62" stroke="${P.beardD}" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M200 262 Q176 244 146 268 Q160 290 200 276 Q240 290 254 268 Q224 244 200 262Z" fill="${P.bigbeard}" stroke="${P.beardD}" stroke-width="4"/>`;
  if(P.crown)s+=`<path d="M112 180 L106 106 L134 138 L156 92 L180 134 L200 84 L220 134 L244 92 L266 138 L294 106 L288 180 Q200 154 112 180Z" fill="${P.crown}"/><path d="M112 180 Q200 154 288 180 L289 164 Q200 138 111 164Z" fill="#000" opacity=".14"/>`;
  if(P.santa){const h=e.hat||0;s+=`<path d="M106 178 Q110 70 200 44 Q${262+h*.4} ${30+h*.2} ${306+h} ${108+Math.abs(h)*.2} Q${300+h*.5} 128 ${286+h*.5} 120 Q276 112 288 138 Q296 158 294 178Z" fill="${P.top}"/><path d="M150 100 Q190 70 240 84" stroke="${P.topD}" stroke-width="8" fill="none" stroke-linecap="round" opacity=".7"/><circle cx="${304+h}" cy="${126+Math.abs(h)*.2}" r="30" fill="${P.trim}"/><path d="M94 196 Q86 152 120 152 Q200 128 280 152 Q314 152 306 196 Q300 214 270 206 Q200 188 130 206 Q100 214 94 196Z" fill="${P.trim}"/><path d="M130 176 q12 -10 24 0 M186 166 q12 -10 24 0 M242 172 q12 -8 24 2" stroke="${P.trimD}" stroke-width="5" fill="none"/>`;}
  const by=(P.santa?212:200)+e.browY, bc=P.fake?'#2a1c14':(P.santa||P.johns)?'#CFCBC1':P.hair;
  s+=`<g transform="rotate(${e.brow} 165 ${by})"><path d="M146 ${by} L184 ${by}" stroke="${bc}" stroke-width="8" stroke-linecap="round"/></g>`;
  s+=`<g transform="rotate(${-e.brow} 235 ${by})"><path d="M216 ${by} L254 ${by}" stroke="${bc}" stroke-width="8" stroke-linecap="round"/></g>`;
  s+=`<ellipse cx="${165+e.ex}" cy="${236+e.ey}" rx="10" ry="${Math.max(1.5,13*blink)}" fill="#1b1414"/><ellipse cx="${235+e.ex}" cy="${236+e.ey}" rx="10" ry="${Math.max(1.5,13*blink)}" fill="#1b1414"/>`;
  s+=`<circle cx="145" cy="272" r="16" fill="#e2726b" opacity="${e.blush}"/><circle cx="255" cy="272" r="16" fill="#e2726b" opacity="${e.blush}"/>`;
  s+=`<path d="M200 246 Q192 262 200 266" fill="none" stroke="${P.skinD}" stroke-width="6" stroke-linecap="round"/>`;
  s+=MOUTH[e.mouth]||'';
  if(P.shades){const y=e.sg||0;s+=`<g transform="translate(0 ${y})"><path d="M128 222 Q164 212 194 224 Q196 262 162 264 Q130 262 128 222Z M272 222 Q236 212 206 224 Q204 262 238 264 Q270 262 272 222Z" fill="#101214"/><path d="M190 226 Q200 220 210 226" stroke="#E9B93F" stroke-width="7" fill="none"/><path d="M128 224 L106 ${232-y*.8} M272 224 L294 ${232-y*.8}" stroke="#E9B93F" stroke-width="6"/><path d="M142 228 L160 224 L148 248Z M222 228 L240 224 L228 248Z" fill="#fff" opacity=".35"/></g>`;}
  if(P.glasses)s+=`<g fill="none" stroke="#3a2a22" stroke-width="6"><circle cx="165" cy="236" r="26"/><circle cx="235" cy="236" r="26"/><path d="M191 234 L209 234"/></g>`;
  s+=`</g>`;
  if(e.mid)s+=prop(e.mid[0],e.mid[1],e.mid[2],e.mid[3]);
  const arm=(sx,sy,h,side)=>{const cx=sx+side*40, cy=(sy+h[1])/2+50;return `<path d="M${sx} ${sy} Q${cx} ${cy} ${h[0]} ${h[1]}" fill="none" stroke="${P.top}" stroke-width="48" stroke-linecap="round"/><path d="M${sx} ${sy} Q${cx} ${cy} ${h[0]} ${h[1]}" fill="none" stroke="${P.topD}" stroke-width="4" stroke-linecap="round" opacity=".5"/>`};
  if(!P.cape)s+=arm(118,420,e.lh,-1)+arm(282,420,e.rh,1);
  if(e.lp)s+=prop(e.lp[0],e.lh[0]+(e.lp[1]||0),e.lh[1]+(e.lp[2]||0),e.lp[3]);
  if(e.rp)s+=prop(e.rp[0],e.rh[0]+(e.rp[1]||0),e.rh[1]+(e.rp[2]||0),e.rp[3]);
  if(P.santa)[[118,420,e.lh,-1],[282,420,e.rh,1]].forEach(([sx,sy,h,sd])=>{const cx=sx+sd*40,cy=(sy+h[1])/2+50,dx=h[0]-cx,dy=h[1]-cy,l=Math.hypot(dx,dy)||1,ux=dx/l,uy=dy/l;s+=`<path d="M${h[0]-ux*38} ${h[1]-uy*38} L${h[0]-ux*10} ${h[1]-uy*10}" stroke="${P.trim}" stroke-width="64"/>`;});
  if(!P.cape)s+=`<circle cx="${e.lh[0]}" cy="${e.lh[1]}" r="24" fill="${P.skin}"/><circle cx="${e.rh[0]}" cy="${e.rh[1]}" r="24" fill="${P.skin}"/>`;
  s+=`</g>`;
  return s;
}
function blinkAt(t,seed){const c=(t+seed)%3.7;return c<0.12?Math.abs(c-0.06)/0.06:1;}
function draw(id,who,o){const el=document.getElementById(id);const s=who+JSON.stringify(o);if(el._s!==s){el.innerHTML=person(who,o);el._s=s;}}
/* timing helpers */
const $=id=>document.getElementById(id);
const cl=x=>Math.max(0,Math.min(1,x));
const p=(t,a,b)=>cl((t-a)/(b-a));
const eo=x=>1-Math.pow(1-x,3);
const eio=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const eb=x=>{const c=1.70158,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const lerp=(a,b,k)=>a+(b-a)*k;
function show(el,k,dy=0,sc=1,dx=0){el.style.opacity=k;el.style.transform=`translate(${dx}px,${dy}px) scale(${sc})`;}
function win(t,a,b,f=0.3){return Math.min(p(t,a,a+f),1-p(t,b-f,b));}
function typed(s,k){return s.slice(0,Math.round(s.length*cl(k)));}
function setCap(tv,CAP,from,to){
  let cap='',ca0=0; CAP.forEach(([a,s])=>{if(tv>=a){cap=s;ca0=a;}});
  if(tv<from||tv>=to)cap='';
  const ce=$('cap'); const ch=cap?`<em>${cap}</em>`:''; if(ce._h!==ch){ce.innerHTML=ch;ce._h=ch;}
  const cke=eb(p(tv,ca0,ca0+0.22)); ce.style.opacity=cap?p(tv,ca0,ca0+0.06):0; ce.style.transform=`translateY(${(1-cke)*20}px) scale(${0.95+0.05*cke})`;
}

/* Biscuit the dog. viewBox 0 0 360 300. o: {groomed, bow, wag (t), look: -1 left / 1 right, tongue, dy, step} */
function dog(o){
  o=Object.assign({groomed:false,bow:false,wag:0,look:1,tongue:true,dy:0,step:0,blink:1,sad:false},o);
  const F='#D7A96E',D='#B4834C',E='#7a4f2a';
  const sw=Math.sin(o.wag*14)*22;
  let s=`<g transform="translate(0 ${o.dy})">`;
  // tail
  s+=`<g transform="rotate(${sw} 70 150)"><path d="M70 150 Q30 110 44 70" stroke="${F}" stroke-width="${o.groomed?26:22}" fill="none" stroke-linecap="round"/>${o.groomed?`<circle cx="44" cy="68" r="22" fill="${F}"/>`:[[40,80],[52,100],[34,96]].map(([x,y])=>`<path d="M${x} ${y} l-16 -10" stroke="${D}" stroke-width="7" stroke-linecap="round"/>`).join('')}</g>`;
  // legs
  const lg=(x,ph)=>`<rect x="${x}" y="${190+Math.max(0,Math.sin(o.step*12+ph))*-14}" width="30" height="${70}" rx="13" fill="${D}"/><ellipse cx="${x+15}" cy="${262+Math.max(0,Math.sin(o.step*12+ph))*-14}" rx="20" ry="11" fill="${F}"/>`;
  s+=lg(90,0)+lg(126,3.1)+lg(206,1.5)+lg(240,4.6);
  // body
  s+=`<ellipse cx="170" cy="170" rx="${o.groomed?104:108}" ry="${o.groomed?58:62}" fill="${F}"/>`;
  if(!o.groomed){for(let i=0;i<16;i++){const a=Math.PI*(1.05+i*0.06),x=170+112*Math.cos(a+Math.PI*0.95),y=170+64*Math.sin(a+Math.PI*0.95);s+=`<path d="M${x} ${y} l${(i%2?14:-12)} ${(i%3?16:-12)}" stroke="${D}" stroke-width="9" stroke-linecap="round"/>`;}
    s+=[[120,140],[160,190],[210,150],[240,190],[140,170]].map(([x,y])=>`<path d="M${x} ${y} q10 -18 22 -4" stroke="${D}" stroke-width="7" fill="none" stroke-linecap="round"/>`).join('');}
  else s+=`<path d="M90 150 Q170 120 260 150" stroke="#fff" stroke-width="8" fill="none" opacity=".35" stroke-linecap="round"/>`;
  // head
  const hx=o.look>0?262:92, fl=o.look>0?1:-1;
  s+=`<g transform="translate(${hx} 110) scale(${fl} 1)">`;
  s+=`<path d="M-50 -30 Q-80 20 -54 64 Q-34 70 -30 20Z" fill="${E}"/>`; // ear back
  s+=`<circle cx="0" cy="0" r="${o.groomed?60:64}" fill="${F}"/>`;
  if(!o.groomed)s+=[[-40,-50],[-14,-64],[14,-62],[40,-46],[-56,-20],[54,-20]].map(([x,y],i)=>`<path d="M${x} ${y} l${i%2?10:-10} -24" stroke="${D}" stroke-width="10" stroke-linecap="round"/>`).join('');
  s+=`<ellipse cx="44" cy="22" rx="38" ry="28" fill="#EBC79A"/><ellipse cx="74" cy="12" rx="13" ry="10" fill="#2a1d17"/>`;
  s+=`<path d="M52 44 Q64 52 76 42" stroke="#2a1d17" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  if(o.tongue)s+=`<path d="M58 46 Q62 74 74 70 Q80 58 72 46Z" fill="#E5677A"/>`;
  // eyes, covered by a shaggy fringe when not groomed
  s+=`<ellipse cx="22" cy="-8" rx="9" ry="${Math.max(1.5,11*o.blink)}" fill="#1b1414"/>`+`<ellipse cx="-14" cy="-10" rx="8" ry="${Math.max(1.5,10*o.blink)}" fill="#1b1414"/>`;
  if(o.sad)s+=`<path d="M8 -28 L34 -22 M-24 -28 L-4 -32" stroke="${E}" stroke-width="6" stroke-linecap="round"/>`;
  if(!o.groomed)s+=`<path d="M-50 -34 Q-20 6 4 -18 Q20 8 44 -12 Q54 -20 56 -40 Q20 -66 -30 -58 Z" fill="${D}"/>`;
  else s+=`<path d="M-40 -46 Q0 -76 40 -48" stroke="${F}" stroke-width="20" fill="none"/>`;
  s+=`<path d="M-30 -36 Q-74 4 -46 70 Q-22 74 -18 16Z" fill="${E}" transform="translate(4 0)"/>`; // front ear
  if(o.bow)s+=`<g transform="translate(-8 -66) rotate(-12)"><path d="M0 0 L-46 -28 L-46 28Z" fill="#FF5FA2"/><path d="M0 0 L46 -28 L46 28Z" fill="#FF5FA2"/><circle r="14" fill="#E23D86"/></g>`;
  s+=`</g></g>`;
  return s;
}
function drawDog(id,o){const el=document.getElementById(id);const s=JSON.stringify(o);if(el._s!==s){el.innerHTML=dog(o);el._s=s;}}

/* side-view car, viewBox -180 -90 360 170, wheels at y=50. o: {c: body colour, foam: 0..1, shine: 0..1, wheel: angle} */
function car(o){
  o=Object.assign({c:'#D94F3D',foam:0,shine:0,wheel:0,dirt:0},o);
  let s=`<ellipse cx="0" cy="72" rx="170" ry="12" fill="rgba(0,0,0,.18)"/>`;
  s+=`<path d="M-170 40 Q-172 0 -140 -8 L-90 -14 Q-60 -70 -10 -72 L60 -72 Q100 -70 124 -14 L150 -8 Q174 0 172 40 Z" fill="${o.c}"/>`;
  s+=`<path d="M-76 -16 Q-52 -60 -14 -62 L-14 -16Z" fill="#cfe6f2"/><path d="M-2 -62 L56 -62 Q90 -60 110 -16 L-2 -16Z" fill="#cfe6f2"/>`;
  s+=`<rect x="-170" y="16" width="342" height="10" fill="rgba(0,0,0,.15)"/><rect x="150" y="0" width="22" height="12" rx="4" fill="#FFE9A0"/><rect x="-172" y="2" width="16" height="12" rx="4" fill="#E5484D"/>`;
  if(o.dirt>0)s+=`<g opacity="${o.dirt}">${[[-120,20],[-60,30],[20,24],[90,30],[130,10],[-140,0]].map(([a,b])=>`<ellipse cx="${a}" cy="${b}" rx="26" ry="10" fill="#7a6a52" opacity=".6"/>`).join('')}</g>`;
  [[-104,50],[104,50]].forEach(([x,y])=>{s+=`<circle cx="${x}" cy="${y}" r="30" fill="#1b1f22"/><circle cx="${x}" cy="${y}" r="14" fill="#c7ccd0"/><path d="M${x-12} ${y} L${x+12} ${y}" stroke="#7d868b" stroke-width="5" transform="rotate(${o.wheel} ${x} ${y})"/>`;});
  if(o.shine>0)s+=`<g opacity="${o.shine}" fill="#fff"><path d="M-40 -40 l6 -16 l6 16 l16 6 l-16 6 l-6 16 l-6 -16 l-16 -6z"/><path d="M120 -2 l4 -11 l4 11 l11 4 l-11 4 l-4 11 l-4 -11 l-11 -4z"/></g>`;
  if(o.foam>0){let f='';[[-140,-4,30],[-100,-30,34],[-56,-70,30],[-14,-80,34],[30,-78,32],[76,-64,30],[110,-28,32],[150,-4,28],[-60,10,26],[20,6,30],[90,12,26],[-120,30,22]].forEach(([a,b,r],i)=>{if(i/12<o.foam)f+=`<circle cx="${a}" cy="${b}" r="${r}" fill="#fff"/>`;});s+=`<g opacity=".95">${f}</g>`;}
  return s;
}
function drawCar(id,o){const el=document.getElementById(id);const s=JSON.stringify(o);if(el._s!==s){el.innerHTML=car(o);el._s=s;}}

/* side-view bike. viewBox -170 -120 340 210. o: {c (frame colour), a (wheel angle deg), basket} */
function bike(o){
  const c=o.c||'#1AA6A0', a=o.a||0;
  const wheel=(x)=>{let sp='';for(let i=0;i<8;i++){const r=(a+i*22.5)*Math.PI/180;sp+=`<path d="M${x} 40 L${x+56*Math.cos(r)} ${40+56*Math.sin(r)}" stroke="#9aa3a9" stroke-width="3"/>`;}
    return `<circle cx="${x}" cy="40" r="62" fill="none" stroke="#1b1f22" stroke-width="12"/><circle cx="${x}" cy="40" r="54" fill="none" stroke="#c7ccd0" stroke-width="3"/>${sp}<circle cx="${x}" cy="40" r="8" fill="#5f6b70"/>`;};
  let s=wheel(-100)+wheel(100);
  s+=`<g fill="none" stroke="${c}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"><path d="M-100 40 L-20 40 L-44 -46 Z"/><path d="M-20 40 L66 -46 L-44 -46"/><path d="M66 -46 L100 40"/></g>`;
  s+=`<path d="M-44 -46 L-52 -72" stroke="#1b1f22" stroke-width="10" stroke-linecap="round"/><path d="M-78 -76 Q-52 -84 -28 -76" stroke="#1b1f22" stroke-width="16" stroke-linecap="round" fill="none"/>`;
  s+=`<path d="M66 -46 L58 -84 Q74 -92 92 -84" stroke="#1b1f22" stroke-width="9" stroke-linecap="round" fill="none"/>`;
  s+=`<circle cx="-20" cy="40" r="16" fill="#5f6b70"/><path d="M-20 40 L${-20+26*Math.cos(a*Math.PI/90)} ${40+26*Math.sin(a*Math.PI/90)}" stroke="#1b1f22" stroke-width="7" stroke-linecap="round"/>`;
  if(o.basket)s+=`<path d="M78 -100 L146 -100 L138 -58 L86 -58Z" fill="#C8955A" stroke="#a87a44" stroke-width="4"/>`;
  return s;
}
function drawBike(id,o){const el=document.getElementById(id);const s=JSON.stringify(o);if(el._s!==s){el.innerHTML=bike(o);el._s=s;}}

/* side-view box van. viewBox -280 -170 560 320. o: {c, t (text), tc, wheel} */
function van(o){
  const c=o.c||'#1F7AE0', w=o.wheel||0;
  let s=`<ellipse cx="0" cy="138" rx="260" ry="14" fill="rgba(0,0,0,.18)"/>`;
  s+=`<path d="M-260 110 L-260 -150 Q-260 -160 -250 -160 L120 -160 Q150 -160 170 -130 L240 -40 Q262 -14 262 20 L262 110 Z" fill="${c}"/>`;
  s+=`<path d="M140 -140 L210 -46 L140 -46 Z" fill="#cfe6f2"/><rect x="-250" y="70" width="512" height="14" fill="rgba(0,0,0,.15)"/>`;
  s+=`<text x="-60" y="-50" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="58" fill="${o.tc||'#fff'}" letter-spacing="-2">${o.t||''}</text>`;
  s+=`<text x="-60" y="2" text-anchor="middle" font-family="Inter,sans-serif" font-weight="700" font-size="28" fill="${o.tc||'#fff'}" opacity=".85">${o.sub||''}</text>`;
  if(o.url)s+=`<rect x="-250" y="28" width="380" height="42" rx="10" fill="${o.urlBg||'rgba(255,255,255,.18)'}"/><text x="-60" y="58" text-anchor="middle" font-family="Inter,sans-serif" font-weight="800" font-size="27" fill="${o.tc||'#fff'}">${o.url}</text>`;
  s+=`<rect x="236" y="0" width="26" height="22" rx="5" fill="#FFE9A0"/>`;
  [[-170,110],[170,110]].forEach(([x,y])=>{s+=`<circle cx="${x}" cy="${y}" r="40" fill="#1b1f22"/><circle cx="${x}" cy="${y}" r="18" fill="#c7ccd0"/><path d="M${x-16} ${y} L${x+16} ${y}" stroke="#7d868b" stroke-width="6" transform="rotate(${w} ${x} ${y})"/>`;});
  return s;
}

/* ---- 15 Dec: tin robot chatbot. Origin: between the feet. About 430 tall, 260 wide.
   o: {eye colour, mood: on|happy|sleep|x|look, blink, talk (bool), la/ra arm angles (0 down, 90 out, 180 up), open 0..1 (chest door), inside (svg), key (deg), lh/rh svg in hands, badge (svg on door), tilt, bob, ant} */
function robot(o){
  o=Object.assign({eye:'#FFB02E',mood:'on',blink:1,talk:false,t:0,la:12,ra:12,open:0,inside:'',key:0,lh:'',rh:'',badge:'',tilt:0,bob:0,lx:0,ly:0,ant:1,medal:0,droop:0},o);
  const e=o.eye; let s=`<g transform="translate(0 ${o.bob})">`;
  // wind-up key behind the shoulder
  const kx=Math.cos(o.key*Math.PI/180);
  s+=`<g transform="translate(-112 -300)"><rect x="-10" y="-8" width="60" height="16" fill="#B5862F"/><g transform="translate(-14 0) scale(1 ${0.25+0.75*Math.abs(kx)})"><circle cy="-26" r="24" fill="none" stroke="#E0AF48" stroke-width="13"/><circle cy="26" r="24" fill="none" stroke="#C79432" stroke-width="13"/></g></g>`;
  // legs
  s+=`<g transform="translate(0 ${-o.bob})">`;
  [-48,48].forEach(x=>{s+=`<rect x="${x-19}" y="-92" width="38" height="72" fill="#5C7E8C"/><path d="M${x-19} -78 h38 M${x-19} -62 h38 M${x-19} -46 h38" stroke="#3F5D69" stroke-width="5"/><path d="M${x-40} 0 Q${x-40} -34 ${x} -34 Q${x+40} -34 ${x+40} 0Z" fill="#C8372D"/><path d="M${x-40} 0 Q${x-40} -34 ${x} -34 Q${x-24} -26 ${x-24} 0Z" fill="#fff" opacity=".18"/>`;});
  s+=`</g>`;
  const arm=(side,a,held)=>{ // ribbed arm
    const r=a*Math.PI/180, sx=side*104, sy=-238, ex=sx+side*Math.sin(r)*118, ey=sy+Math.cos(r)*118, mx=(sx+ex)/2+side*Math.cos(r)*16, my=(sy+ey)/2+Math.sin(r)*16;
    return `<path d="M${sx} ${sy} Q${mx} ${my} ${ex} ${ey}" stroke="#4E6F7C" stroke-width="32" fill="none" stroke-linecap="round"/><path d="M${sx} ${sy} Q${mx} ${my} ${ex} ${ey}" stroke="#86A9B5" stroke-width="32" fill="none" stroke-dasharray="7 9"/><g transform="translate(${ex} ${ey}) rotate(${-side*a})">${held||''}<circle r="25" fill="#C8372D"/><circle cx="-7" cy="-8" r="8" fill="#fff" opacity=".3"/></g><circle cx="${sx}" cy="${sy}" r="24" fill="#E0AF48"/><circle cx="${sx}" cy="${sy}" r="9" fill="#9b7424"/>`;};
  // body
  s+=`<rect x="-104" y="-272" width="208" height="192" rx="26" fill="url(#gTin)"/><rect x="-104" y="-272" width="208" height="192" rx="26" fill="url(#gTinS)"/>`;
  [[-88,-256],[88,-256],[-88,-96],[88,-96]].forEach(([x,y])=>{s+=`<circle cx="${x}" cy="${y}" r="6" fill="#E0AF48"/>`;});
  // chest
  s+=`<rect x="-68" y="-244" width="136" height="136" rx="14" fill="#14242B"/>`;
  if(o.open>0.02)s+=`<g clip-path="url(#cChest)">${o.inside||''}</g>`;
  const sc=1-1.25*o.open; // hinged on the left
  s+=`<g transform="translate(-68 0) scale(${sc} 1) translate(68 0)"><rect x="-68" y="-244" width="136" height="136" rx="14" fill="${sc<0?'#6F919D':'#A9C6CF'}"/>${sc>0?`<rect x="-58" y="-234" width="116" height="116" rx="10" fill="none" stroke="#6F919D" stroke-width="5"/>${o.badge||`<circle cx="-28" cy="-190" r="13" fill="${e}"/><circle cx="8" cy="-190" r="13" fill="#C8372D"/><rect x="-42" y="-160" width="84" height="12" rx="6" fill="#6F919D"/><rect x="-42" y="-140" width="56" height="12" rx="6" fill="#6F919D"/>`}${o.badge?"":`<circle cx="54" cy="-176" r="8" fill="#E0AF48"/>`}`:''}</g>`;
  s+=arm(-1,o.la,o.lh)+arm(1,o.ra,o.rh);
  if(o.medal>0)s+=`<g transform="translate(0 ${-190-60*(1-o.medal)}) scale(${o.medal})"><path d="M-40 -86 L0 -6 L40 -86" stroke="#C62F2B" stroke-width="16" fill="none"/><circle r="36" cy="20" fill="#E9B93F"/><circle r="26" cy="20" fill="#F7D777"/><path d="M0 2 l6 12 l13 2 l-10 9 l3 13 l-12 -7 l-12 7 l3 -13 l-10 -9 l13 -2z" fill="#C9912A"/></g>`;
  // head
  s+=`<g transform="translate(0 ${o.droop*18}) rotate(${o.tilt} 0 -280)"><rect x="-26" y="-296" width="52" height="30" fill="#4E6F7C"/>`;
  s+=`<path d="M0 -424 L0 -462" stroke="#4E6F7C" stroke-width="9"/><circle cy="-470" r="26" fill="${e}" opacity="${0.3*o.ant}"/><circle cy="-470" r="14" fill="${o.ant>0.5?e:'#7b5a1c'}"/>`;
  s+=`<rect x="-122" y="-382" width="24" height="56" rx="8" fill="#E0AF48"/><rect x="98" y="-382" width="24" height="56" rx="8" fill="#C79432"/>`;
  s+=`<rect x="-102" y="-426" width="204" height="138" rx="34" fill="url(#gTin)"/><rect x="-102" y="-426" width="204" height="138" rx="34" fill="url(#gTinS)"/><path d="M-80 -410 Q0 -424 70 -412" stroke="#fff" stroke-width="8" opacity=".45" fill="none" stroke-linecap="round"/>`;
  s+=`<rect x="-82" y="-404" width="164" height="98" rx="24" fill="#10222A"/>`;
  const by=-362+o.ly;
  [-38,38].forEach((x,i)=>{const ex=x+o.lx;
    s+=`<circle cx="${ex}" cy="${by}" r="36" fill="${e}" opacity=".22"/>`;
    if(o.mood==='happy')s+=`<path d="M${ex-19} ${by+9} Q${ex} ${by-24} ${ex+19} ${by+9}" stroke="${e}" stroke-width="11" fill="none" stroke-linecap="round"/>`;
    else if(o.mood==='sleep')s+=`<path d="M${ex-17} ${by+4} L${ex+17} ${by+4}" stroke="${e}" stroke-width="9" stroke-linecap="round"/>`;
    else s+=`<ellipse cx="${ex}" cy="${by}" rx="20" ry="${Math.max(2,21*o.blink)}" fill="${e}"/><circle cx="${ex-6}" cy="${by-7}" r="${6*o.blink}" fill="#fff" opacity=".85"/>`;});
  if(o.talk){for(let i=0;i<5;i++){const h=5+11*Math.abs(Math.sin(o.t*17+i*1.4));s+=`<rect x="${-30+i*13}" y="${-324-h/2}" width="8" height="${h}" rx="3" fill="${e}"/>`;}}
  else s+=o.mood==='sleep'?`<path d="M-16 -322 L16 -322" stroke="${e}" stroke-width="6" stroke-linecap="round"/>`:`<path d="M-24 -328 Q0 -312 24 -328" stroke="${e}" stroke-width="7" fill="none" stroke-linecap="round"/>`;
  s+=`</g></g>`; return s;
}
const ROBO_DEFS=`<linearGradient id="gTin" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B7D3DA"/><stop offset=".5" stop-color="#8FB1BC"/><stop offset="1" stop-color="#6C909D"/></linearGradient><linearGradient id="gTinS" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#14303a" stop-opacity=".38"/></linearGradient><clipPath id="cChest"><rect x="-68" y="-244" width="136" height="136" rx="14"/></clipPath>`;
/* toys, origin bottom centre, about 100 tall */
const TOY={
 teddy:c=>`<g><circle cx="-24" cy="-92" r="14" fill="${c}"/><circle cx="24" cy="-92" r="14" fill="${c}"/><circle cx="0" cy="-74" r="32" fill="${c}"/><ellipse cx="0" cy="-28" rx="36" ry="32" fill="${c}"/><circle cx="-34" cy="-12" r="14" fill="${c}"/><circle cx="34" cy="-12" r="14" fill="${c}"/><ellipse cx="0" cy="-26" rx="20" ry="20" fill="#fff" opacity=".3"/><ellipse cx="0" cy="-66" rx="14" ry="10" fill="#fff" opacity=".5"/><circle cx="0" cy="-70" r="4" fill="#2a1a12"/><circle cx="-12" cy="-80" r="4" fill="#2a1a12"/><circle cx="12" cy="-80" r="4" fill="#2a1a12"/></g>`,
 ball:(a,b)=>`<g><circle cy="-40" r="40" fill="${a}"/><path d="M-40 -40 Q0 -70 40 -40 Q0 -10 -40 -40Z" fill="${b}"/><circle cx="-14" cy="-58" r="8" fill="#fff" opacity=".45"/></g>`,
 blocks:()=>`<g font-family="Inter" font-weight="900" font-size="32" fill="#fff" text-anchor="middle"><rect x="-50" y="-48" width="48" height="48" rx="6" fill="#C8372D"/><text x="-26" y="-13">A</text><rect x="2" y="-48" width="48" height="48" rx="6" fill="#2E86C1"/><text x="26" y="-13">B</text><rect x="-24" y="-98" width="48" height="48" rx="6" fill="#E0A22E"/><text x="0" y="-63">C</text></g>`,
 rocket:()=>`<g><path d="M0 -118 Q30 -80 24 -20 L-24 -20 Q-30 -80 0 -118Z" fill="#F4EFE6"/><path d="M0 -118 Q16 -98 21 -80 L-21 -80 Q-16 -98 0 -118Z" fill="#C8372D"/><circle cy="-58" r="11" fill="#2E86C1"/><path d="M-24 -50 L-44 -6 L-20 -18Z M24 -50 L44 -6 L20 -18Z" fill="#C8372D"/><path d="M-12 -18 L0 4 L12 -18Z" fill="#E0A22E"/></g>`,
 drum:()=>`<g><rect x="-42" y="-62" width="84" height="62" fill="#C8372D"/><path d="M-42 -56 L-21 -6 L0 -56 L21 -6 L42 -56" stroke="#F2C75C" stroke-width="5" fill="none"/><rect x="-46" y="-68" width="92" height="12" rx="5" fill="#F4EFE6"/><rect x="-46" y="-8" width="92" height="10" rx="5" fill="#F4EFE6"/><path d="M-20 -72 L30 -96 M20 -72 L-30 -96" stroke="#B98A4e" stroke-width="6" stroke-linecap="round"/></g>`,
 rings:()=>`<g>${[['#C8372D',46],['#E0A22E',38],['#4f9a5f',30],['#2E86C1',22]].map(([c,r],i)=>`<rect x="${-r}" y="${-24-i*21}" width="${2*r}" height="20" rx="10" fill="${c}"/>`).join('')}<circle cy="-96" r="11" fill="#F4EFE6"/></g>`,
 boat:()=>`<g><path d="M-48 -26 L48 -26 L32 0 L-32 0Z" fill="#2E86C1"/><path d="M0 -30 L0 -112" stroke="#8a5a3a" stroke-width="6"/><path d="M6 -108 L44 -36 L6 -36Z" fill="#F4EFE6"/><path d="M-6 -94 L-34 -36 L-6 -36Z" fill="#C8372D"/></g>`,
 duck:()=>`<g><ellipse cx="-4" cy="-36" rx="42" ry="28" fill="#F2C230"/><circle cx="26" cy="-72" r="23" fill="#F2C230"/><path d="M44 -74 L66 -68 L44 -60Z" fill="#E0702E"/><circle cx="32" cy="-78" r="4" fill="#1b1414"/><circle cx="-24" cy="-6" r="10" fill="#C8372D"/><circle cx="18" cy="-6" r="10" fill="#C8372D"/></g>`
};
/* wooden train, origin at rail level under the engine's nose, running right. a = wheel angle */
function train(t,o){
  o=Object.assign({n:3,load:['ball','teddy','blocks'],parcels:false,steam:1},o); const a=t*260;
  const wh=(x,r)=>`<circle cx="${x}" cy="${-r}" r="${r}" fill="#8E2A22"/><circle cx="${x}" cy="${-r}" r="${r*.45}" fill="#E9B93F"/><path d="M${x-r*.8} ${-r} L${x+r*.8} ${-r}" stroke="#5a1813" stroke-width="5" transform="rotate(${a} ${x} ${-r})"/>`;
  let s='';
  for(let i=o.n-1;i>=0;i--){const x=-290-i*170, b=Math.sin(t*9+i)*1.5;
    s+=`<g transform="translate(0 ${b})">`;
    if(o.parcels){const c=['#C8372D','#1AA6A0','#E0A22E'][i%3];s+=`<rect x="${x-46}" y="-128" width="92" height="76" rx="6" fill="${c}"/><rect x="${x-8}" y="-128" width="16" height="76" fill="#fff" opacity=".75"/><path d="M${x} -128 q-30 -30 -34 -6 q4 10 34 6 q30 4 34 -6 q-4 -24 -34 6" fill="#fff" opacity=".85"/>`;}
    else {const k=o.load[i%o.load.length];s+=`<g transform="translate(${x} -60) scale(.8)">${k==='ball'?TOY.ball('#E0A22E','#C8372D'):k==='teddy'?TOY.teddy('#B07B4C'):TOY[k]()}</g>`;}
    s+=`<rect x="${x-70}" y="-66" width="140" height="44" rx="8" fill="${['#2E6F9E','#E0A22E','#3E8E5E'][i%3]}"/><rect x="${x-70}" y="-66" width="140" height="12" rx="6" fill="#fff" opacity=".22"/></g><rect x="${x+70}" y="-36" width="32" height="8" fill="#5a4030"/>${wh(x-42,18)}${wh(x+42,18)}`;}
  s+=`<rect x="-190" y="-150" width="86" height="116" rx="8" fill="#C8372D"/><rect x="-172" y="-132" width="50" height="42" rx="6" fill="#FFE2A8"/><rect x="-204" y="-164" width="114" height="18" rx="8" fill="#8E2A22"/><rect x="-110" y="-100" width="100" height="66" rx="30" fill="#2F7A52"/><rect x="-110" y="-100" width="90" height="16" rx="8" fill="#fff" opacity=".22"/><path d="M-52 -98 L-58 -146 L-18 -146 L-24 -98Z" fill="#1f2b26"/><rect x="-64" y="-154" width="52" height="12" rx="5" fill="#E9B93F"/><circle cx="-10" cy="-66" r="13" fill="#F7D777"/><rect x="-196" y="-40" width="196" height="14" fill="#5a4030"/>${wh(-156,28)}${wh(-84,20)}${wh(-34,20)}`;
  if(o.steam)for(let i=0;i<4;i++){const k=(t*0.9+i/4)%1;s+=`<circle cx="${-38-k*110}" cy="${-160-k*90}" r="${12+k*26}" fill="#fff" opacity="${0.55*(1-k)}"/>`;}
  return s;
}
function parcel(w,h,c,r){return `<g><rect x="${-w/2}" y="${-h}" width="${w}" height="${h}" rx="8" fill="${c}"/><rect x="${-w/2}" y="${-h}" width="${w*0.3}" height="${h}" rx="8" fill="#fff" opacity=".1"/><rect x="-10" y="${-h}" width="20" height="${h}" fill="${r}"/><rect x="${-w/2}" y="${-h/2-9}" width="${w}" height="18" fill="${r}"/><path d="M0 ${-h} C-50 ${-h-54} -70 ${-h+6} 0 ${-h} C70 ${-h+6} 50 ${-h-54} 0 ${-h}Z" fill="${r}"/></g>`;}

/* the bookings notebook, centred, about 260 x 340 at scale 1 */
const NBOOK=k=>`<g transform="scale(${k})"><rect x="-122" y="-162" width="256" height="336" rx="18" fill="#000" opacity=".25"/><rect x="-126" y="-168" width="252" height="332" rx="18" fill="#0C7773"/><rect x="-126" y="-168" width="40" height="332" rx="14" fill="#095a57"/><rect x="-70" y="-110" width="172" height="110" rx="10" fill="#FFF8E6"/><text x="16" y="-60" text-anchor="middle" font-family="Inter" font-weight="900" font-size="31" fill="#1b1f22" letter-spacing="-1">SANTA</text><text x="16" y="-22" text-anchor="middle" font-family="Inter" font-weight="900" font-size="27" fill="#CC2A22" letter-spacing="-1">BOOKINGS</text><rect x="84" y="-168" width="14" height="332" fill="#F2C230"/></g>`;
/* what is left of it: a soggy pink lump, dripping */
const MUSH=k=>`<g transform="scale(${k})"><path d="M-140 -30 Q-170 -120 -70 -120 Q-20 -170 50 -126 Q150 -130 140 -30 Q176 50 90 70 Q40 110 -20 76 Q-130 100 -140 -30Z" fill="#F7A3C4"/><path d="M-110 -40 Q-40 -80 20 -50 T116 -50 M-120 0 Q-40 -30 30 0 T120 0 M-90 42 Q-20 20 40 44" stroke="#E0709F" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M-70 -96 L-10 -112 L2 -84 L-60 -70Z" fill="#FFE3EE"/><path d="M-56 -88 L-14 -98" stroke="#7FA6B8" stroke-width="6" opacity=".7"/><path d="M60 -90 Q96 -84 104 -60 L70 -56Z" fill="#7FBDB9"/><path d="M-80 74 q-12 34 0 44 q12 -10 0 -44 M30 84 q-14 44 0 56 q14 -12 0 -56 M92 62 q-9 28 0 36 q9 -8 0 -36" fill="#F7A3C4"/></g>`;
