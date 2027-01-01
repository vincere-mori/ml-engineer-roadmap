const root=document.documentElement
const en=root.lang==="en"
const c=root.dataset.c==="ai"
const t=(ru,english)=>en?english:ru
const qs=(s,el=document)=>el.querySelector(s)
const all=(s,el=document)=>Array.from(el.querySelectorAll(s))
const modal=qs("dialog")
const icon=(key,size=20)=>`<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="${key==="ok"?"m4 12 5 5L20 6":"M12 3v18m-7-7 7 7 7-7"}"/></svg>`
qs("#all").onclick=()=>modal.showModal()
qs(".reset",modal).onclick=()=>modal.close()
modal.addEventListener("click",e=>{
 if(e.target.closest("a"))modal.close()
 if(e.target!==modal)return
 const box=modal.getBoundingClientRect()
 if(e.clientX<box.left||e.clientX>box.right||e.clientY<box.top||e.clientY>box.bottom)modal.close()
})

function followAnchor(){
 let key
 try{key=decodeURIComponent(location.hash.slice(1))}catch{return}
 if(!key)return
 const node=document.getElementById(key)||document.getElementsByName(key)[0]
 if(!node)return
 for(let el=node;el;el=el.parentElement){
   if(el.tagName==="DETAILS")el.open=true
 }
 node.scrollIntoView({block:"start"})
}
window.addEventListener("hashchange",followAnchor)
window.addEventListener("load",followAnchor,{once:true})
for(const a of all('a[href^="#"]')){
 a.addEventListener("click",()=>{if(a.hash===location.hash)followAnchor()})
}

async function copyCode(btn){
 const pre=qs("pre",btn.closest('.codebox')),original=btn.innerHTML;
 try{await navigator.clipboard.writeText(pre.textContent)}
 catch{
 let sel=window.getSelection(),r=document.createRange();r.selectNodeContents(pre);sel.removeAllRanges();sel.addRange(r);
 if(!document.execCommand("copy")){btn.textContent=t('Нажми Ctrl+C','Press Ctrl+C');return}sel.removeAllRanges();
 }
 btn.innerHTML=icon('ok',16)+t('Скопировано','Copied');setTimeout(()=>{btn.innerHTML=original},1800);
}

for(const btn of all('.copy'))btn.onclick=()=>copyCode(btn)

for (const code of all("pre.python code")){
 const expr=/("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')|(#[^\n]*)|(\b(?:for|if|as|def|class|and|or|is|None|True|False|import|from|in|not|else|elif|raise|return|with|try|except|while|pass)\b)|(\b\d+\.?\d*\b)/g
 const txt=code.textContent
 code.textContent=''
 let i=0
 for(const m of txt.matchAll(expr)){
   const span=document.createElement("span")
   span.className=m[1]?'s':m[2]?'m':m[3]?'k':'n'
   span.textContent=m[0]
   code.append(txt.slice(i,m.index),span)
   i=m.index+m[0].length
 }
 code.append(txt.slice(i))
}
