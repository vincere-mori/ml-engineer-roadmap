const data={off:new Set(),checked:false,q:'locker PIN',submitted:false}
const key="lesson-"+location.pathname.split("/").slice(0,-3).join("/")+"-transfer"
try{
 const saved=JSON.parse(sessionStorage.getItem(key))
 sessionStorage.removeItem(key)
 if(saved && saved.page===location.pathname && Date.now()-saved.time<60000){
  data.off=new Set(saved.off)
  data.checked=saved.checked
  data.q=saved.q
  data.submitted=saved.submitted
 }
}catch{}
qs(".language").addEventListener("click",e=>{
 try{
  sessionStorage.setItem(key,JSON.stringify({...data,off:[...data.off],time:Date.now(),page:e.currentTarget.pathname}))
 }catch{}
})
function scriptSum(matches){
 let strokes={
   '2':'M5 29C10 9 41-1 45 15S15 56 0 72C17 66 34 69 48 73',
   '3':'M5 22C15 3 49-4 48 12S34 29 21 36C64 22 43 75 7 73Q0 71 2 65',
   '4':'M25 4L3 46L51 44M45 8L30 74',
   '6':'M49 7C28-1-10 55 10 69C35 87 60 25 34 32Q20 34 9 51',
   '7':'M4 12L55 7Q32 33 18 74M17 38L43 36',
   '1':'M1 33Q13 26 31 4Q28 20 22 40T13 74',
   '5':'M54 8L16 10L7 43C60 3 56 70 19 73Q2 74 2 64',
   '0':'M38 6C18-7-13 64 12 72C41 84 65 9 34 7Q26 7 23 13',
   '₽':'M6 72L23 6M15 10C79-8 62 42 4 42M0 55L39 53'
 };
 let d=['0','500','1 000','1 500'][3-data.off.size]+' ₽';
 if(matches!==undefined)return '<svg viewBox="-6 -3 70 89" aria-hidden="true"><path fill="none" d="'+strokes[matches]+'" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="5.9"/></svg>';
 let x=0,span='';
 d.split('').forEach((l,i)=>{
  if(l===' '){x+=18;return}
  span+=`<path transform="translate(${x} ${5+1.6*Math.sin(i*84)}) rotate(${Math.sin(i*19.7)*4})" d="${strokes[l]}"/>`;
  x+=l==='1'?38:53
 });
 return `<svg class="drawsum" viewBox="-5 -6 301 115" aria-hidden="true"><g transform="translate(${(282-x)*.5} 2)" fill="none" stroke="currentColor" stroke-width="5.7" stroke-linecap="round" stroke-linejoin="round">${span}<path d="M-3 96Q${x*.38} 86 ${x+8} 91Q${x*.75} 90 ${x*.31} 101" stroke-width="3.4"/></g></svg>`;
}

function studio(){
const rgen=seed=>()=>((seed=Math.imul(seed,1664525)+1013904223|0)>>>0)/4294967296;
function surface(w,h,k=2){
 let can=document.createElement('canvas');can.width=w*k;can.height=h*k;
 let pen=can.getContext('2d',{willReadFrequently:true});pen.scale(k,k);
 return [can,pen];
}
function grain(){
 let [can,p]=surface(156,156,1),bits=p.createImageData(156,156),rng=rgen(192);
 for(let k=0;k<bits.data.length;k+=4){
  bits.data[k]=bits.data[k+1]=bits.data[k+2]=rng()>.49?255:0;bits.data[k+3]=~~(rng()*28)
 }
 p.putImageData(bits,0,0);
 root.style.setProperty('--grain','url('+can.toDataURL()+')');
}
grain();
const textures={};
function texture(w,h,kind){
 if(textures[kind])return textures[kind];
 const W=w*2,H=h*2,rng=rgen(562),{sin,cos,abs,floor,exp}=Math;
 const lum=new Int16Array(W*H),offset=new Int32Array(W*H),alpha=new Uint8Array(W*H);
 const thermal=kind==='print',card=kind==='card',kraft=kind==='kraft';
 const xx=Float32Array.from({length:W},(_,x)=>x/2),dx=xx.map(x=>2.4*sin(x*.024+.5)+.5*sin(x*.088+1)+.2*cos(x*.213));
 const cuts=xx.map((x,i)=>2+rng()*(thermal?1.25:.55)+(thermal?abs(x%7-3.5)*.87:0));
 const cutsB=xx.map((x,i)=>2+rng()*(thermal?1.7:.5)+(thermal?abs((x+1)%7-3.5)*.91:0));
 const shade=d=>d>80||d< -80?0:exp(-abs(d)*.18)*(d<0?18:-25)+exp(-abs(d)*.05)*(d<0?4:-4);
 const fold=Float32Array.from({length:3400},(_,n)=>shade((n-1700)/4));
 const ridge=d=>fold[Math.min(3399,Math.max(0,Math.round(d*4+1700)))];
 let z=0;
 for(let iy=0;iy<H;iy++){
  const y=iy*.5,t=iy/H,wy=3*sin(y*.024+.2)+1.3*cos(y*.068+.18)+2.4*(t-.5),bleed=rng(),a=sin(y*.019+3),b=sin(y*.04+.76),fibre=bleed>.945?7*rng():0;
  let fiber=0;
  for(let ix=0;ix<W;ix++,z++){
   const x=ix*.5,s=ix/W,u=dx[ix],v=wy;
   let tone=0;
   let sx=0,sy=0;
   if(thermal){
    let d=y-170+x*.039+u*.22, d2=y-373-x*.095-u*.55;
    let d3=x-96+y*.13+.4*v, d4=x-303-y*.08-.45*v;
    sx=.83*v+.86*a*u+.35*(s-.5)*b+2.2*(s-.5);
    sy=.62*u+1.13*sin(.024*y+.01*x)+.36*cos(x*.025-y*.061)+.95*(s-.5)*v;
    tone=5.2*cos(.034*y+.015*x)+3.3*sin(.022*x+.012*y)+3*cos(.049*x-.021*y)
      +4.8*b-3.2*a*u+ridge(d)*.88+ridge(d2)*1.5+ridge(d3)*.77+ridge(d4)*.57
      -ridge(y-.55*x-246)*.41-ridge(y-.19*x-367)*.35+ridge(y+.22*x-106)*.33
      +ridge(y+.34*x-430)*.44+.48*ridge(x-y*.54+96)+ridge(x+y*.43-380)*.35;
    if(y<80)tone+=ridge(y+.49*x-53)*1.6;
    if(y>h-82)tone+=ridge(x+y-893)*2+ridge(x*.6-y+501)*1.4+ridge(y-.38*x-405)*.8;
   }else if(card){
    sx=v*.26;sy=u*.5; tone=.42*ridge(x+y*.08-145)+ridge(y-x*.044-172)+ridge(x+y*.63-496)*.45+2*b+1.5*a*u+3*cos(.034*y+.018*x)+ridge(y-.54*x-210)*.41;
   }else{
    sx=.12*v;sy=u*.12;tone=5*ridge(x+y*.008-103)+ridge(x-y*.27-258)*.29+3*sin(x*.063-y*.03)+2.1*cos(x*.084+y*.016)+1.8*sin(.7*x);
   }
   const ix2=floor(ix+sx*2+1+rng()*.43),iy2=floor(iy+sy*2+1+rng()*.53);
   if(ix2<(thermal?14:4)+rng()*1.5||ix2>=W-(thermal?14:4)-rng()||iy2<cuts[ix]*2+(thermal?10:4)||iy2>=H-cutsB[ix]*2-(thermal?10:4))continue;
   offset[z]=ix2+iy2*W;alpha[z]=255;
   const fuzz=rng()+rng()-1;
   fiber=fiber*.55+fuzz*3;
   lum[z]=Math.round(tone+(fuzz*(kraft?36:thermal?18:16))+fiber+(thermal?fibre:0))
  }
 }
 return textures[kind]={alpha,lum,offset};
}
function press(dst,src,w,h,kind){
 const {alpha,lum,offset}=texture(w,h,kind);
 const px=src.getImageData(0,0,w*2,h*2).data;
 if(dst.width!==w*2||dst.height!==h*2){dst.width=w*2;dst.height=h*2}
 const ctx=dst.getContext('2d'),raw=ctx.createImageData(w*2,h*2),out=raw.data;
 const ink=kind!=='kraft',rng=rgen(250);
 for(let k=0,j=0;k<offset.length;k++,j+=4){
  const i=offset[k]*4;
  if(!alpha[k])continue;
  let q=lum[k];
  if(ink&&px[i]<88)q+=rng()>.978?75+rng()*66:rng()*21;
  out[j]=px[i]+q;out[j+1]=px[i+1]+q;out[j+2]=px[i+2]+q;out[j+3]=255
 }
 ctx.putImageData(raw,0,0)
}
function stationery(p){
 const text=(s,x,y,font,align='left',fill='#11110f',max=990)=>{
  p.textAlign=align;p.fillStyle=fill;p.font=font;p.fillText(s,x,y,max);
 };
 const rule=(x,y,w,style='plain',thick=1,color='#191816')=>{
  p.save();p.strokeStyle=color;p.lineWidth=thick;
  if(style==='dash')p.setLineDash([7,5]);
  p.beginPath();p.moveTo(x,y);p.lineTo(x+w,y);p.stroke();p.restore();
 };
 const bars=(x,y,w,h)=>{
  const rng=rgen(70);p.fillStyle='#11110f';
  for(let i=x; i<x+w;){let t=1+Math.floor(rng()*3.7);p.fillRect(i,y,t,h);i+=t+1+Math.floor(rng()*3)}
 };
 const cross=(x,y,w,j)=>{
   const rng=rgen(109-j);
   p.save();p.strokeStyle='#c02612';p.lineJoin=p.lineCap='round';
   for(let k=0;k<4;k++){
    p.lineWidth=1.25+rng()*1.8;
    p.beginPath();p.moveTo(x+5*rng(),y+7+rng()*2);p.bezierCurveTo(x+76*rng(),y-1+rng()*7,x+w-56,y-3+rng()*3,x+w-3+rng()*6,y-4-rng()*3);p.stroke();
   }
   p.restore()
 };
 return {text,rule,bars,cross};
}
function bill(){
 const [sheet,p]=surface(398,548),{text,rule,bars,cross}=stationery(p);
 const ink='#181814',mono='Consolas,"Courier New",monospace';
 p.fillStyle='#f7f7f0';p.fillRect(0,0,398,548);
 p.save();p.translate(165,32);p.strokeStyle=ink;p.lineJoin='round';p.lineCap='round';p.lineWidth=5.2;
 p.stroke(new Path2D('M14 23L25 4M54 23L43 4'));
 p.fillStyle=ink;p.fill(new Path2D('M2 20h64q3 0 3 3v4q0 2-3 2h-3l-6 22q-.6 3-4 3H15q-3 0-4-3L5 29H2q-3 0-3-3v-3q0-3 3-3Z'));
 p.strokeStyle='#f7f7f0';p.lineWidth=3.4;
 p.stroke(new Path2D('M18 32l3 13M29 32l1 13M40 32l-1 13M51 32l-3 13'));
 p.restore();
 text(t('Универмаг','The Market'),199,124,'italic 900 39px Arial, sans-serif','center',ink,310);
 text(t('Касса 03            21:48','Till 03             21:48'),199,156,'bold 19px '+mono,'center');
 rule(39,178,320,'dash',1.6);
 text(t('Заказ','Order'),45,205,'18px '+mono);
 text(t('Сумма, ₽','Rubles'),317,205,'18px '+mono,'right');
 const off=data.off;
 [7,7,8].forEach((num,j)=>{
  let y=248+j*49;
  text(t('№ ','# ')+num,45,y,'bold 29px '+mono);
  text('500.00',317,y,'bold 27px '+mono,'right');
  if(off.has(j))cross(34,y-9,285,j);
 });
 rule(39,376,320,'dash',1.6);
 text(t('ИТОГО','TOTAL'),39,420,'bold 35px '+mono);
 text(((3-off.size)*500).toFixed(2),359,420,'bold 35px '+mono,'right');
 bars(59,448,280,38);
 text('0 1 0 7   0 1 0 7   0 1 0 8',199,505,'bold 14px '+mono,'center');
 press(qs('.print'),p,398,548,'print')
}
function mail(){
 const [base,p]=surface(468,465);
 p.fillStyle='#c59a69';p.fillRect(0,0,468,465);
 let {text,rule,bars}=stationery(p);
 const tape=(at,width)=>{
  p.save();p.fillStyle='#dba66450';p.fillRect(at,0,width,470);
  const g=p.createLinearGradient(at,0,at+width,0);
  for(const [j,col] of [[0,'#61360b4d'],[.024,'#99662651'],[.06,'#f3bc7370'],[.078,'#ffffff41'],[.1,'#ffffff30'],[.21,'#ffffff0b'],[.38,'#ffffff20'],[.71,'#2e120326'],[.75,'#f4d6b05e'],[.93,'#d7b89554'],[.968,'#ffffff4a'],[1,'#58340456']])g.addColorStop(j,col);
  p.fillStyle=g;p.fillRect(at,0,width,470);p.restore()
 };
 p.fillStyle='#684021';p.fillRect(312,0,3,470);
 tape(258,112);
 p.fillStyle='#473120';
 p.fill(new Path2D("M28 61V33H21L32 18L43 33H36V61ZM53 61V33H46L57 18L68 33H61V61ZM20 65H68V69H20Z"));
 bars(360,376,82,55);rule(22,433,404,'plain',1.6,'#66442b');
 text(t('Служба доставки','Parcel service'),25,417,'bold 19px Arial','left','#56391f');
 press(qs('.parcel'),p,468,465,'kraft')
}
function waybill(highlight){
 let [paper,p]=surface(404,323);
 p.fillStyle='#f8f8f1';p.fillRect(0,0,404,323);
 const {text,rule,bars}=stationery(p);
 p.fillStyle='#10100e';p.fillRect(22,22,68,58);
 text('P',55,70,'900 54px Arial','center','#fdfdf2');
 text(t('Постаматы','Parcel lockers'),103,47,'bold 26px Arial');
 text(t('Справочник / 03','Help desk / 03'),104,70,'16px Consolas,monospace');
 bars(293,26,78,51);
 rule(22,95,358,'plain',2);
 const pair=search();
 [['the','locker','code'],['expires','in','48','hours']].forEach((row,j)=>{
  let x=23,y=146+j*46;
  row.forEach((s,i)=>{
   const font='bold 35px Arial';p.font=font;
   const w=p.measureText(s).width;
   if(highlight&&pair.includes(s)){
    p.save();p.translate(x-3,y-24);p.fillStyle='#ffe12d';p.transform(1,-.028,-.12,1,1.5,1.3);p.fillRect(0,0,w+7,30);p.restore()
   }
   text(s,x,y,font);x+=w+9;
  })
 });
 rule(22,217,358,'plain',2);
 bars(24,232,212,45);text('4 8 0 6   1 7 0 5   2 9 0 3',125,295,'15px Consolas','center');
 p.save();p.translate(313,261);p.rotate(.07);
 p.strokeStyle='#151513';p.lineWidth=2.5;
 p.stroke(new Path2D('M-31-15L0-29 31-16 31 13 1 29-31 15Z M-31-15L1-1 31-16M1-1V29M-15-22L16-8V6'));
 p.restore();
 press(qs('.waybill'),p,404,323,'card')
}
return {bill,mail,waybill}
}
function search(){const words=new Set(data.q.toLowerCase().trim().split(/\s+/));return 'the locker code expires in 48 hours'.split(' ').filter(w=>words.has(w))}
function checks(){
 const hero=qs('.scene'),board=qs('.board'),message=qs('.report'),out=qs('.outcome'),hint=qs('.moreQ'),form=qs('.submit'),reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
 const reset=qs('.restart');
 const change=(el,x)=>{if(!reduce)el.animate([{translate:'0 0'},{translate:`${x}px -2px`,offset:.38},{translate:'0 0'}],{duration:270,easing:'ease-out'})};
 const label=t("Разбор на Python","See it in Python");
 const goDown=()=>{
   const h=qs('h2',board);h.tabIndex=-1;h.focus({preventScroll:true});board.scrollIntoView({behavior:reduce?'instant':'smooth'})
 };
 const next=document.createElement("button");next.type='button';next.className="goDown";next.innerHTML=label+icon("down",18);
 next.onclick=goDown;
 if(c)qs('.answer').append(next);else form.append(next);
 function reply(ok,txt){
  message.innerHTML=ok?icon('ok',21):'';
  message.append(txt);message.classList.toggle('good',ok);hint.hidden=true;
 }
 const result=(ok,str)=>{out.innerHTML=ok?icon('ok',22):'';out.append(str);out.classList.toggle('ok',ok)};
 if(c){
  const input=qs('input',hero),code=qs('input',board);input.value=code.value=data.q;
  printer.mail();
  let prev='',frame=0;
  function refresh(origin){
   if(origin){data.q=origin.value;data.submitted=false}
   if(input!==origin)input.value=data.q;
   if(code!==origin)code.value=data.q;
   code.style.width=Math.min(14,Math.max(3,Array.from(data.q).length+.1))+'ch';
   let hits=search(),ok=hits.length>=2;
   all('.phrase').forEach((s,j)=>{s.innerHTML='"'+(j?'expires in 48 hours':'the locker code').split(' ').map(w=>hits.includes(w)?'<mark>'+w+'</mark>':w).join(' ')+(j?'':' ')+'"'});
   qs('.marker').innerHTML=`<span class="hit">${scriptSum(hits.length)}</span><small><span class="sr">${hits.length} </span>${t(hits.length===1?"совпадение":hits.length>1&&hits.length<=4?"совпадения":"совпадений",hits.length===1?"match":"matches")}</small>`;
   const key=(data.submitted||origin===code?'yes':'no')+hits.join(',');
   if(key!==prev){prev=key;cancelAnimationFrame(frame);
    const draw=()=>{if(hero.isConnected)printer.waybill(origin===code||data.submitted)};
    if(!origin||origin===input)draw();else frame=requestAnimationFrame(draw)
   }
   let verdict=ok?t("Совпали "+hits.join(", ")+". Статья найдена.","Matched "+hits.join(", ")+". Article found."):hits.length?t("Нашлось только «"+hits[0]+"». Нужно ещё одно слово.","Only “"+hits[0]+"” matches. One more word is needed."):t("В запросе нет слов из статьи.","No words match yet.");
   result(ok,verdict);
   if(!data.submitted){reply(false,'');return}
   if(!data.q.trim()){reply(false,t('Введи хотя бы одно слово.','Enter a word to start.'));return}
   if(ok){
    reply(true,t('Код действует 48 часов.','The code expires in 48 hours.'));change(qs('.waybill'),-4)
   }else{
    reply(false,verdict);hint.hidden=false;hint.textContent=t("Подсказка","Hint");
    hint.onclick=()=>{reply(false,t("Попробуй заменить PIN на code.","Try replacing PIN with code."));input.focus()}
   }
  }
  input.oninput=()=>refresh(input);code.oninput=()=>refresh(code);
  code.onkeydown=e=>{if(e.key==='Enter')code.blur()};
  form.onsubmit=e=>{e.preventDefault();data.submitted=true;refresh()};
  reset.onclick=()=>{data.q='locker PIN';data.submitted=false;refresh();code.focus({preventScroll:true})};
  refresh();
 }else{
  function refresh(moved=false){
   const off=data.off,price=500*(3-off.size),ok=off.size===1&&!off.has(2);
   all('.record').forEach(el=>el.setAttribute("aria-pressed",off.has(+el.dataset.row)));
   all('.total').forEach(el=>el.textContent=t(`Выручка ${price} рублей`,`Revenue ${price} rubles`));
   printer.bill();qs('.marker').innerHTML=scriptSum();
   if(moved){change(qs('.bill'),-2);change(qs('.marker'),2)}
   const verdict=ok?t('Верно. Два заказа по 500 рублей.','Right. Two orders at 500 rubles each.'):off.has(2)?t('У заказа 8 нет копии. Верни его в отчёт.','Order 8 appears only once. Put it back.'):off.size>1?t('Оставь одну из двух записей о заказе 7.','Keep one copy of order 7.'):t('Сравни номера заказов. Какой повторяется?','Compare the order numbers. Which one repeats?');
   reply(ok&&data.checked,data.checked?verdict:'');
   result(ok,ok?t("В списке остались заказы 7 и 8. Каждый учтён один раз.","Orders 7 and 8 are each counted once."):
     off.has(2)&&off.size===1?t('Сумма верная, но заказ 8 пропал, а заказ 7 учтён дважды.','The total is right, but order 8 is missing and order 7 is counted twice.'):
     !off.size?t('Сейчас заказ 7 посчитан дважды.','Order 7 is counted twice.'):verdict);
  }
  all('.record').forEach(el=>el.onclick=()=>{const j=+el.dataset.row;if(data.off.has(j))data.off.delete(j);else data.off.add(j);data.checked=false;refresh(true)});
  qs('.undo').onclick=reset.onclick=()=>{data.off.clear();data.checked=false;refresh(true)};
  form.onsubmit=e=>{e.preventDefault();data.checked=true;refresh()};
  refresh();
 }
}

const printer=studio()
checks()
