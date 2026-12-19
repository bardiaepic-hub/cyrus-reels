/* 19 Dec: Joy the gift wrapper (dark curls, red bow, emerald jumper, red apron with a tape reel), Vera who owns the fictional Ribbon & Co (cream coat, gold bow, bob),
   Greg from the office party, the party crowd and the queue. Based on person() from earlier reels. New flags: bowhair, redapron, coat, partyhat. New option: P (overrides), shadesOn. */
const PEOPLE={
 joy:{skin:'#A86F4B',skinD:'#8A5638',hair:'#2B1712',top:'#12805F',topD:'#0B5A43',style:'messy',bowhair:'#E8323F',redapron:true,legs:'#2B2F55',boots:'#F2C14E'},
 vera:{skin:'#F6D3BC',skinD:'#DBAA90',hair:'#B4552D',top:'#F4E8D0',topD:'#CBB68C',style:'long',coat:'#D9A441',bowhair:'#D9A441',glasses:true,legs:'#4A3A2A',boots:'#D9A441'},
 greg:{skin:'#F0BE9C',skinD:'#D29A78',hair:'#B5562B',top:'#2F6FC0',topD:'#22528F',style:'short',jumper:true,partyhat:'#F2C14E',beard:true,legs:'#3c4048',boots:'#17191B'},
 q1:{skin:'#8A5A3C',skinD:'#704630',hair:'#1a120d',top:'#7A4E9E',topD:'#5f3c7d',style:'fade',scarf:'#F2F0E8',legs:'#3c4048',boots:'#E5484D'},
 q2:{skin:'#F2CBB0',skinD:'#D8AA8C',hair:'#C9803A',top:'#E0673A',topD:'#B34C24',style:'pony',puffer:true,legs:'#34466B',boots:'#2B2F33'},
 q3:{skin:'#C98F68',skinD:'#A87250',hair:'#2a1a12',top:'#1AA6A0',topD:'#0C7773',style:'neat',scarf:'#E5484D',legs:'#2B3A55',boots:'#8a5c34'},
 q4:{skin:'#EBB594',skinD:'#CB9272',hair:'#8d8577',top:'#B23A5C',topD:'#8A2A46',style:'bun',puffer:true,glasses:true,legs:'#3c4048',boots:'#4A3426'},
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
  if(kind==='mic')s=MIC(1);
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
  if(P.style==='bun')return `<path d="M108 220 C104 146 150 124 200 124 C250 124 296 146 292 220 C278 176 246 160 200 166 C156 160 122 176 108 220Z" fill="${P.hair}"/>`;
  if(P.style==='messy')return `<g>${[[120,150,34],[160,118,36],[205,108,38],[248,122,34],[282,156,30],[176,150,22],[230,146,20]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${P.hair}"/>`).join('')}<path d="M168 96 q-14 -40 18 -54" stroke="${P.hair}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M250 104 q22 -34 52 -26" stroke="${P.hair}" stroke-width="10" fill="none" stroke-linecap="round"/></g>`;
  if(P.style==='fade')return `<path d="M112 210 C108 140 152 126 200 126 C248 126 292 140 288 210 C276 168 244 152 200 152 C156 152 124 168 112 210Z" fill="${P.hair}"/><path d="M108 214 L112 250 M292 214 L288 250" stroke="${P.hair}" stroke-width="10" opacity=".35"/>`;
  if(P.style==='short')return `<path d="M108 214 C100 132 152 112 200 112 C252 112 300 132 292 214 C282 172 250 150 206 154 C176 162 138 164 116 178 C110 190 108 200 108 214Z" fill="${P.hair}"/>`;
  if(P.style==='neat')return `<path d="M110 206 C104 130 150 110 202 110 C254 110 298 132 290 206 C284 166 262 144 236 140 C204 150 160 136 134 150 C120 164 112 184 110 206Z" fill="${P.hair}"/><path d="M134 150 C170 122 230 118 262 140" stroke="#3a2a22" stroke-width="5" fill="none" opacity=".6"/>`;
  return '';
}
function person(who,o){
  const P=Object.assign({},PEOPLE[who],(o&&o.P)||{});
  const e=Object.assign({brow:0,browY:0,eye:1,ex:0,ey:0,mouth:'smile',tilt:0,dy:0,lh:[150,470],rh:[250,470],lp:null,rp:null,mid:null,blush:.25,hairBounce:0},o);
  if((e.mouth==='grin'||e.mouth==='smile')&&e.brow>0&&!P.shades)e.brow=-4;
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
  if(P.wax)s+=`<path d="M200 400 L200 1000" stroke="${P.topD}" stroke-width="7"/>${[470,540,610].map(y=>`<circle cx="216" cy="${y}" r="7" fill="#C9A24A"/>`).join('')}<path d="M84 560 h84 v30 h-84Z M232 560 h84 v30 h-84Z" fill="${P.topD}"/><path d="M84 590 h84 v78 h-84Z M232 590 h84 v78 h-84Z" fill="${P.top}" stroke="${P.topD}" stroke-width="5"/><path d="M70 470 Q64 560 68 690" stroke="${P.topD}" stroke-width="6" fill="none" opacity=".6"/><path d="M132 382 L196 440 L176 470 L112 410Z M268 382 L204 440 L224 470 L288 410Z" fill="#6B4A2E"/>`;
  if(P.labcoat)s+=`<path d="M156 376 L200 560 L244 376Z" fill="#1AA6A0"/><path d="M172 376 L200 424 L228 376Z" fill="${P.skinD}"/><path d="M200 560 L200 1000" stroke="${P.topD}" stroke-width="6"/><path d="M156 374 L200 560 L150 480 L128 396Z M244 374 L200 560 L250 480 L272 396Z" fill="#E6EEEF" stroke="${P.topD}" stroke-width="4"/><path d="M236 600 h72 v70 h-72Z" fill="none" stroke="${P.topD}" stroke-width="5"/><rect x="252" y="574" width="10" height="46" rx="5" fill="#1F5FA8"/><rect x="268" y="580" width="10" height="40" rx="5" fill="#E5484D"/><path d="M150 380 Q140 500 178 520 Q200 530 200 560 M250 380 Q262 470 246 500" stroke="#2b2f33" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="246" cy="512" r="16" fill="#9aa3a9" stroke="#2b2f33" stroke-width="5"/>`;
  if(e.mud)s+=[[96,560,26],[130,640,18],[290,470,22],[270,700,30],[110,760,34],[180,800,20]].map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#5B3A22"/><circle cx="${x+r}" cy="${y+r*.6}" r="${r*.4}" fill="#5B3A22"/>`).join('');
  if(P.pinny)s+=`<path d="M122 440 L278 440 L306 1000 L94 1000 Z" fill="#F6F3EA"/>${[...Array(7)].map((_,i)=>`<path d="M${136+i*21.5} 440 L${112+i*29} 1000" stroke="#2A5CA8" stroke-width="10"/>`).join('')}<path d="M122 440 L278 440 L279 462 L121 462Z" fill="#1E4684"/><path d="M134 446 L158 376 M266 446 L242 376" stroke="#1E4684" stroke-width="13"/><path d="M104 640 Q200 664 296 640" stroke="#1E4684" stroke-width="16" fill="none"/>`;
  if(P.redapron)s+=`<path d="M126 446 L274 446 L304 1000 L96 1000 Z" fill="#E8323F"/><path d="M126 446 L274 446 L276 468 L124 468Z" fill="#B81F2C"/><path d="M136 452 L160 376 M264 452 L240 376" stroke="#B81F2C" stroke-width="13"/><path d="M130 640 h140 v96 q-70 26 -140 0Z" fill="#C92733"/><circle cx="176" cy="630" r="30" fill="#F2C14E"/><circle cx="176" cy="630" r="13" fill="#B81F2C"/><path d="M204 640 l34 10 l-4 10 l-36 -10Z" fill="#F7E6B0"/>`;
  if(P.coat)s+=`<path d="M170 380 L200 470 L230 380 L262 392 L214 520 L214 1000 H186 V520 L138 392Z" fill="${P.coat}"/><circle cx="236" cy="590" r="9" fill="${P.coat}"/><circle cx="236" cy="670" r="9" fill="${P.coat}"/><path d="M90 640 h66 M244 720 h66" stroke="${P.topD}" stroke-width="9" stroke-linecap="round"/>`;
  if(P.sheepskin)s+=`<path d="M200 400 L200 1000" stroke="${P.topD}" stroke-width="7"/>${[500,590,680].map(y=>`<ellipse cx="222" cy="${y}" rx="9" ry="13" fill="#5A3A20"/>`).join('')}<path d="M84 640 h74 M242 640 h74" stroke="${P.topD}" stroke-width="10" stroke-linecap="round"/><path d="M60 780 H340" stroke="#F3E6CC" stroke-width="46" stroke-linecap="round"/>`;
  if(P.vneck)s+=`<path d="M166 378 L200 440 L234 378" fill="${P.skinD}"/><rect x="236" y="470" width="50" height="10" rx="4" fill="#fff" opacity=".8"/>`;
  if(P.johns)s+=`<path d="M200 400 L200 1000" stroke="${P.topD}" stroke-width="5"/>${[450,520,590].map(y=>`<circle cx="200" cy="${y}" r="8" fill="#fff" stroke="${P.topD}" stroke-width="3"/>`).join('')}<path d="M120 400 Q128 560 116 700 M280 400 Q272 560 284 700" stroke="#CC2A22" stroke-width="26" fill="none"/><rect x="104" y="610" width="28" height="22" rx="5" fill="#E9C46A"/><rect x="268" y="610" width="28" height="22" rx="5" fill="#E9C46A"/><path d="M46 690 Q200 720 354 690 L356 1000 L44 1000Z" fill="#CC2A22"/>`;
  if(P.santa)s+=`<path d="M50 560 Q20 640 34 720 L366 720 Q380 640 350 560Z" fill="${P.top}"/><path d="M70 450 Q60 540 66 600 M330 450 Q340 540 334 600" stroke="${P.topD}" stroke-width="6" fill="none" opacity=".6"/><path d="M174 380 L226 380 L230 720 L170 720Z" fill="${P.trim}"/><path d="M174 420 q8 14 0 28 M226 470 q-8 14 0 28 M174 530 q8 14 0 28" stroke="${P.trimD}" stroke-width="6" fill="none"/><path d="M30 622 Q200 660 370 622 L372 676 Q200 714 28 676Z" fill="#17191B"/><rect x="158" y="628" width="84" height="72" rx="10" fill="#E9B93F"/><rect x="176" y="645" width="48" height="38" rx="5" fill="#17191B"/><path d="M28 706 Q200 744 372 706 L374 748 Q200 786 26 748Z" fill="${P.trim}"/><path d="M104 384 Q120 350 200 356 Q280 350 296 384 Q306 420 270 424 Q200 440 130 424 Q94 420 104 384Z" fill="${P.trim}"/>`;
  s+=`<rect x="176" y="300" width="48" height="80" rx="20" fill="${P.skinD}"/>`;
  if(P.waist)s+=`<path d="M200 388 L156 364 L156 412Z M200 388 L244 364 L244 412Z" fill="#C8372D"/><circle cx="200" cy="388" r="11" fill="#9e2a22"/>`;
  if(P.sheepskin)s+=`<path d="M112 372 Q96 440 150 476 Q186 440 198 404 Q214 440 250 476 Q304 440 288 372 Q250 392 200 394 Q150 392 112 372Z" fill="#F7EBD3"/><path d="M128 400 q10 12 2 26 M158 420 q10 10 4 24 M270 400 q-10 12 -2 26 M240 420 q-10 10 -4 24" stroke="#DCC79F" stroke-width="5" fill="none" stroke-linecap="round"/>`;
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
  if(P.bowhair)s+=`<g transform="translate(262 112) rotate(16)"><path d="M0 0 C-34 -46 -78 -44 -74 -4 C-76 34 -34 38 0 0Z M0 0 C34 -46 78 -44 74 -4 C76 34 34 38 0 0Z" fill="${P.bowhair}"/><path d="M-12 -6 Q-40 -22 -58 -10 M12 -6 Q40 -22 58 -10" stroke="#000" stroke-opacity=".2" stroke-width="6" fill="none" stroke-linecap="round"/><circle r="15" fill="${P.bowhair}"/><circle r="15" fill="#000" opacity=".16"/></g>`;
  if(P.partyhat)s+=`<path d="M138 140 L196 -10 L262 134 Q200 112 138 140Z" fill="${P.partyhat}"/><path d="M152 104 L244 84 M170 58 L224 46" stroke="#E5484D" stroke-width="14"/><circle cx="196" cy="-10" r="18" fill="#fff"/>`;
  if(P.headscarf)s+=`<path d="M100 206 C92 120 140 88 200 88 C262 88 310 120 300 206 Q286 158 200 152 Q114 158 100 206Z" fill="${P.headscarf}"/>${[[132,148],[168,118],[206,130],[244,112],[270,150],[150,170],[226,104],[186,98]].map(([x,y])=>`<circle cx="${x}" cy="${y-6}" r="7" fill="#fff" opacity=".9"/>`).join('')}<path d="M196 100 C150 60 132 66 140 96 Q160 112 196 104Z M204 100 C250 60 268 66 260 96 Q240 112 204 104Z" fill="${P.headscarf}" stroke="#C98A12" stroke-width="5"/><circle cx="200" cy="98" r="15" fill="#DB9C1C"/>`;
  if(e.gravy)s+=`<path d="M176 306 Q190 316 186 340 Q180 350 176 338Z M214 300 Q228 312 222 326Z" fill="#6A3216"/><circle cx="240" cy="296" r="6" fill="#D99A48"/><circle cx="162" cy="300" r="5" fill="#D99A48"/>`;
  if(P.flatcap)s+=`<path d="M100 186 C92 112 150 84 214 86 C290 88 318 130 304 186 Q200 158 100 186Z" fill="#8A6A4A"/><path d="M100 186 Q200 152 304 186 Q330 196 318 208 Q200 172 92 208 Q84 198 100 186Z" fill="#6B4F35"/><path d="M128 120 Q190 96 270 112 M116 150 Q200 126 296 148 M150 96 L140 168 M196 88 L194 162 M244 90 L252 164" stroke="#A98663" stroke-width="4" fill="none" opacity=".75"/><circle cx="208" cy="88" r="9" fill="#6B4F35"/>`;
  if(e.mud)s+=`<ellipse cx="146" cy="294" rx="20" ry="12" fill="#5B3A22"/><circle cx="252" cy="186" r="11" fill="#5B3A22"/><circle cx="170" cy="304" r="7" fill="#5B3A22"/>`;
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
  if(P.flour)s+=`<path d="M252 262 l20 -6 M256 274 l22 -4" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".9"/>`;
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

