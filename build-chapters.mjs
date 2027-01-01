import {execFileSync} from "node:child_process"
import {mkdirSync, readdirSync, readFileSync, writeFileSync, copyFileSync} from "node:fs"
import {basename, dirname, join} from "node:path"
import {fileURLToPath} from "node:url"

const root = dirname(fileURLToPath(import.meta.url))
const output = join(root,"map")
const course = "ml"
const c = Number(course === "ai")
const repo = course + "-engineer-roadmap"
const site = "https://vincere-mori.github.io/" + repo + "/"
const gh = () => "https://github.com/vincere-mori/" + repo
const files = readdirSync(join(root,"docs","ru")).filter(name => name.endsWith(".md")).sort()
const count = files.filter(name => /^\d\d_/.test(name)).length
const slug = name => basename(name,".md").replaceAll("_","-")
const esc = s => s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll('"',"&quot;")
const read = path => readFileSync(path,"utf8").replaceAll("\r","")
function write(path,text) {
  mkdirSync(dirname(path),{recursive:true})
  writeFileSync(path,text.trimEnd()+"\n")
}
const menu = [
  ["Python и тесты","Математика","Данные","Сравнение моделей","Нейросети","Поиск и RAG","Выпуск модели","ML-система","Первая работа","Проект для портфолио","Книги и курсы","Вопросы и ответы","Задача на ревью"],
  ["Python and tests","Math","Working with data","Comparing models","Neural networks","Search and RAG","Model deployment","ML system design","Your first job","Portfolio project","Books and courses","FAQ","Code review"]
]
const intro = [
  ["В кассовом отчёте задвоился заказ. Найди повтор на чеке, напиши функцию на Python и проверь её на трёх тестах.","Find a duplicate on a receipt. Write a Python function that counts each purchase once and test it on three cases."],
  ["Сравни рукописные цифры по пикселям, пройди шаг градиентного спуска и проверь эффект скидки в A/B-тесте.","Compare handwritten digits by their pixels, try a gradient descent step and test a discount in an A/B experiment."],
  ["Собери признаки по заказам в Python и SQL. Проверь, какие покупки уже были известны на дату прогноза.","Build features in Python and SQL. Check which orders the store actually knew about at prediction time."],
  ["Колл-центр может сделать 100 звонков. Сравни две модели по тому, сколько ушедших клиентов попадёт в каждый список.","A call centre has 100 calls to make. Compare two ranked lists and see how many customers who churned appear in each."],
  ["Обучи сеть на одном батче в PyTorch. Проверь ошибки обучения на 32 рисунках, прежде чем запускать весь набор.","Train a PyTorch network on 32 images. Catch training bugs on one batch before running the full dataset."],
  ["Разбери, как поисковая система выбирает фрагменты для языковой модели и в каком месте может ошибиться RAG.","See how search picks passages for a language model and how to tell a retrieval error from an answer error."],
  ["Повтори расчёт оттока клиентов, подготовь запуск по расписанию и разберись, когда стоит откатить версию модели.","Reproduce a churn prediction, plan a scheduled run and decide when to roll back a model."],
  ["Спроектируй систему машинного обучения. Проследи путь данных до списка звонков и продумай, что делать при сбое.","Design an ML system for a call centre. Follow the data into a call list and plan what happens if the job fails."],
  ["Разбери вакансию ML-инженера и подготовь рассказ о проекте, выборе метрики и ошибках на собеседовании.","Read an ML job posting and prepare to discuss a project, its metric and its mistakes in an interview."],
  ["Спрогнозируй спрос в велопрокате. Сравни модель с простым правилом и проверь, в какие дни она ошибается.","Forecast tomorrow’s bike rentals. Compare your model with a simple rule and find the days it gets wrong."],
  ["Книги, курсы и задания по машинному обучению. Выбери материал под тему проекта и свой уровень подготовки.","Free books, courses and exercises for machine learning. Choose a resource for the next step of your project."],
  ["Как открыть учебный блокнот, запустить примеры по ML, сохранить решение и проверить результат.","Open the ML notebooks, run examples, save your work and check the results."],
  ["В списке из ста клиентов поменялись 54 имени. Найди причину и проверь, можно ли отправить результат в колл-центр.","Fifty-four names changed on a list of a hundred customers. Find the reason before sending the list to the call centre."]
]
const shapes={
 map:`<path d="M3 5l6-2 6 3 6-2v15l-6 2-6-3-6 2zM9 3v15M15 6v15"/>`,
 git:`<path fill="currentColor" stroke="none" d="M12 .85a11.3 11.3 0 0 0-3.57 22.02c.57.11.78-.25.78-.54v-2.1c-3.19.69-3.85-1.35-3.85-1.35-.51-1.33-1.26-1.67-1.26-1.67-1.03-.72.08-.7.08-.7 1.14.07 1.75 1.16 1.75 1.16 1.02 1.76 2.68 1.25 3.33.96.1-.74.4-1.25.73-1.54-2.55-.27-5.21-1.25-5.21-5.65 0-1.25.44-2.26 1.17-3.06-.12-.29-.51-1.45.11-3.02 0 0 .96-.31 3.14 1.16a10.61 10.61 0 0 1 5.73 0c2.18-1.47 3.14-1.16 3.14-1.16.62 1.57.23 2.73.11 3.02.73.8 1.17 1.81 1.17 3.06 0 4.41-2.67 5.37-5.22 5.65.42.37.78 1.06.78 2.14v3.1c0 .29.21.65.79.54A11.3 11.3 0 0 0 12 .85"/>`,
 open:'<path d="M6 18 18 6M6 6h12v12"/>', next:'<path d="M3 12h17m-7-7 7 7-7 7"/>',back:'<path d="M21 12H4m7-7-7 7 7 7"/>',
 reset:'<path d="M4 4v6h6M4 10a8.3 8.3 0 1 1 2.3 8"/>', close:'<path d="M5 5l14 14M5 19 19 5"/>',
 split:'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M12 4v16"/>',
 read:'<path d="M2 4q6-1 10 2 4-3 10-2v15q-6-1-10 2-4-3-10-2V4zm10 2v15"/>',
 list:'<path d="M8 5h13M8 12h13M8 19h13M3 5h.5M3 12h.5M3 19h.5"/>',
 down:'<path d="M12 3v18m-7-7 7 7 7-7"/>',
 help:'<circle cx="12" cy="12" r="9.5"/><path d="M9.1 9a3 3 0 1 1 4.6 2.5c-.97.58-1.7 1-1.7 2.3m0 3v.3"/>',
 review:'<rect x="4" y="4" width="16" height="17" rx="2"/><rect x="8" y="2" width="8" height="4" rx="1" fill="var(--bg)"/><path d="m8.5 13 2.5 2.5 5-5"/>',
 copy:'<rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9q0 2 2 2"/>',
 ok:'<path d="m4 12 5 5L20 6"/>',search:'<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>',

};
const icon=(name,size=19)=>`<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" class="i-${name}">${shapes[name]}</svg>`;
function page(lang,n) {
const en = lang === "en"
const links = menu[Number(en)]
const t = (ru,english) => en ? english : ru
const file = files[n]
const canonical = l => site+l+"/"+slug(file)+"/"
const map = () => en ? "../" : "../../"
const label = () => t("Все главы","All chapters")
const sourceLink = () => gh()+"/blob/main/docs/"+lang+"/"+file
const current = yes => yes ? ' aria-current="page"' : ""
const fmt = v => String(v).padStart(2,"0")
function id(i=n,l=lang,j=c,anchor=""){
 if(j!==c) return "../../../"+(j?"ai-engineer-roadmap":"ml-engineer-roadmap")+"/"+l+"/"+(j?"01-service":"01-foundations")+"/"
 const where = (i===n && l===lang && anchor) ? "" : "../../"+l+"/"+slug(files[i])+"/"
 return where + (anchor ? "#"+anchor : "")
}
function linkTo(raw){
 if(/^(https?:|mailto:)/.test(raw))return raw
 const [name,a] = raw.split("#")
 if(!name)return raw
 const j=files.indexOf(basename(name))
 if(j>=0 && !name.startsWith("../../"))return id(j,name.match(/^\.\.\/(ru|en)\//)?.[1]||lang,c,a)
 const url=new URL(raw,sourceLink())
 if(url.pathname.endsWith("/"))url.pathname=url.pathname.replace("/blob/","/tree/")
 return url.href
}
function index(){
return `<div class="secTitle">${t('Главы','Chapters')}</div><nav aria-label="${label()}">`+
links.slice(0,count).map((s,i)=>`<a class="row" href="${id(i)}"${current(n===i)}><b>${fmt(i+1)}</b>${s}</a>`).join('')+
`<div class="extra">`+links.slice(count).map((s,i)=>`<a class="also" href="${id(count+i)}"${current(n===count+i)}>${icon(['help','read','review'][i+(c?0:i)],18)}${s}</a>`).join('')+`</div></nav>`;
}

function topbar(){
let motif=`<svg aria-hidden="true" width="41" height="32" class="monogram" viewBox="0 0 41 32" fill="none" stroke="currentColor" stroke-width="4.4" stroke-linecap="round"><path d="M3 24H11C20 24 20 7 29 7H37M3 7H11C20 7 20 24 29 24H37"/></svg>`;
return `<header class="mast"><nav class="track">${motif}<a href="${id(c?0:n,lang,0)}"${current(c===0)}>ML <span>Engineer</span></a><a href="${id(c?n:0,lang,1)}"${current(c===1)}>AI <span>Engineer</span></a></nav>
<div class="switcher"><a class="mapBtn" href="${map()}">${icon("map",18)}${t("Карта","Map")}</a>
<a class="remote" href="${sourceLink()}" target="_blank" rel="noopener" aria-label="GitHub">${icon('git',21)}</a><a class="language" href="${id(n,en?'ru':'en')}" hreflang="${en?'ru':'en'}">${t('EN','RU')}</a><button id="all" aria-label="${label()}">${t('Главы','Chapters')}<svg aria-hidden="true" width="21" height="14" stroke="currentColor" stroke-width="2"><path d="M0 3h21M0 11h21"/></svg></button></div></header>`;
}
function labelLine(h){
return `<div class="byline"><a href="${map()}">${t('Глава','Chapter')} ${n+1}</a><i></i>${h}</div>`
}
function indexMap(){
 const X=c?[[10,24],[50,24],[90,24],[135,9],[135,39],[180,24],[220,24],[260,24],[300,24]]:
 [[8,24],[45,24],[82,24],[119,24],[169,6],[169,24],[219,24],[255,24],[291,24],[169,42],[327,24]];
 const line=c?'M10 24H90 C114 24 111 9 135 9S157 24 180 24H300M90 24C115 24 110 39 135 39S157 24 180 24':
 'M8 24H291M119 24C149 24 137 6 169 6S189 24 219 24M119 24C149 24 137 42 169 42S189 24 219 24';
 return `<nav class="micro" aria-label="${label()}"><svg viewBox="-3 -4 ${c?316:341} 56" aria-hidden="true"><path d="${line}" fill="none" stroke="currentColor" stroke-width="1.5"/>${X.map(([x,y],i)=>`<circle cx="${x}" cy="${y}" r="${n===i?7:4.25}" fill="${n===i?'var(--inkB)':'#fff'}" stroke="${n===i?'var(--inkB)':'currentColor'}" stroke-width="1.6"/>`).join('')}</svg>${X.map(([x,y],i)=>`<a title="${i+1}. ${links[i]}" aria-label="${i+1}. ${links[i]}" style="left:${(x+3)*100/(c?316:341)}%;top:${(y+4)*100/56}%" href="${id(i)}"${current(i===n)}></a>`).join('')}</nav>`
}
function front(title,print){
let money=t("Сколько <br>в кассе?","What’s in <br>the till?"),q=t("Код ещё <br>работает?","Is my code <br>still valid?");
let heading=c?q:money;
let prompt=c?t("Сколько действует код от постамата? Исправь запрос так, чтобы хотя бы два разных слова совпали с текстом на посылке.","When does the locker code expire? Edit the query so that at least two different words match the text on the parcel."):
t("Один заказ попал в отчёт дважды. Вычеркни лишнюю строку и проверь выручку за день.","The shop just closed. One order appears twice in the report. Cross out the extra line and check today’s takings.");
const explanation=c?t('Почему PIN не нашёлся','Why PIN didn’t match'):t('Тот же чек в Python','The receipt in Python');
const simple=c?t('Поиск сравнивает слова буквально. Для него <code>PIN</code> и <code>code</code> разные. Измени запрос в первой строке и посмотри, какие слова подсветятся.','Search compares words exactly. It treats <code>PIN</code> and <code>code</code> as different words. Edit the first line to see which words match.'):t('Поле <code>event_id</code> хранит номер заказа, а <code>amount</code> его сумму. Что будет, если убрать заказ 8 вместо одного из двух заказов 7?','Each row holds an order number (<code>event_id</code>) and a payment (<code>amount</code>). What happens if you remove order 8 instead of a copy of order 7?');
let checkName=t('Проверить','Check'),qName=t('Запрос клиента','Customer query'),rating=t('Выручка','Revenue');
const reset=`<button type="button" class="undo" title="${t('Сбросить','Reset')}" aria-label="${t('Сбросить','Reset')}">${icon("reset",22)}</button>`;
const react=`<div class="feedback"><span role="status" class="report"></span><button type="button" class="moreQ" hidden></button></div>`;
const pin=`<input name="query" aria-label="${print?qName:t('Запрос в первой строке','Query in the first line')}" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="60">`;
const submit=`<button type="submit" class="try">${c&&print?t('Найти','Search'):checkName} ${icon('next',23)}</button>`;
const rows=[7,7,8].map((key,j)=>`<button class="record" type="button" data-row="${j}" style="--j:${j}" aria-label="${print?'':t('В коде. ','In code. ')}${t(`Исключить строку ${j+1}, заказ ${key}, 500 рублей`,`Exclude row ${j+1}, order ${key}, 500 rubles`)}" aria-pressed="false">${print?'':`<span class="g">${j+2}</span><span class="codeText">{<b>"event_id"</b>: <em>${key}</em>, <b>"amount"</b>: <em>500</em>},<svg aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 435 28"><path d="M2 22Q258 9 430 7Q324 15 105 17" stroke="currentColor" fill="none" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/></svg></span>`}<i aria-hidden="true"></i></button>`).join('');
if(print){
const item=c?`<div class="package" role="group" aria-label="${t('Статья','Article')}"><canvas class="parcel" aria-hidden="true"></canvas><canvas class="waybill" aria-hidden="true"></canvas><span class="sr">the locker code expires in 48 hours</span></div>`:
`<div class="bill" role="group" aria-label="${t('Кассовый отчёт','Sales report')}"><canvas class="print" aria-hidden="true"></canvas>${rows}<span class="sr total"></span></div>`;
return `<section class="scene" id="exercise"><div class="details"><div class="words">${labelLine(title)}<h1>${heading}</h1><p>${prompt}</p></div><div class="answer"><form class="submit">${c?`<div class="field">${pin}${submit}</div>`:submit+reset}</form>${react}</div></div><div class="thing">${item}</div></section>`
}
const inkArrow=`<svg class="pencil" aria-hidden="true" viewBox="0 0 122 142" preserveAspectRatio="none"><path class="turn" d="M14 10Q12 118 109 111L85 85M109 111L84 131" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke="currentColor"/><path class="brace" d="M6 5C48 4 9 67 53 68C14 70 47 129 5 135M61 68Q93 63 113 66L94 55M113 66L97 79" fill="none" stroke="currentColor" stroke-width="3.6" stroke-linejoin="round" stroke-linecap="round"/></svg>`;
const code=c?`<div class="source languageCode"><div class="stmt"><span class="g">1</span>question = <span class="fieldText"><span>"</span>${pin}<span>"</span></span></div><div class="stmt"><span class="g">2</span>article = (</div><div class="stmt indent"><span class="g">3</span><span class="phrase"></span></div><div class="stmt indent"><span class="g">4</span><span class="phrase"></span></div><div class="stmt"><span class="g">5</span>)</div></div>`:
`<div class="source"><div class="stmt"><span class="g">1</span>orders = [</div>${rows}<div class="stmt"><span class="g">5</span>]</div></div>`;
return `<section class="board" id="python"><div class="explain"><h2>${explanation}</h2>${indexMap()}</div>
<p class="problem">${simple}</p>
<div class="workshop"><div class="workarea">${code}<div class="sideNote">${inkArrow}<div class="scribble"><div class="marker"></div><span class="sr total"></span></div></div></div>
<div class="actions"><div class="outcome" role="status"></div><button type="button" class="restart">${icon("reset",17)}${t("Сначала","Reset")}</button></div></div></section>`
}
function markup(body){
 return body
 .replace(/href="([^"]+)"/g,(_,raw)=>{
    const href=linkTo(raw)
    return `href="${href}"`+(href.startsWith('https:')?' target="_blank" rel="noopener"':'')
 })
 .replace(/<img src="\.\.\/\.\.\/assets\/([\w.-]+)"/g,(_,asset)=>{
    mkdirSync(join(output,"media"),{recursive:true})
    copyFileSync(join(root,"assets",asset),join(output,"media",asset))
    return `<img loading="lazy" decoding="async" src="../../media/${asset}"`
 })
 .replace(/<p><a name="([^"]+)"><\/a><\/p>\s*<details>/g,'<details id="$1">')
 .replace(/<p><\/p>/g,'')
 .replace(/<table>/g,'<div class="tableBox"><table>').replace(/<\/table>/g,'</table></div>')
 .replace(/<pre class="(\w+)"><code>([\s\S]*?)<\/code><\/pre>/g,(_,syntax,code)=>{
  let title=({python:'Python',bash:t('Терминал','Terminal'),json:'JSON',sql:'SQL',powershell:'PowerShell',text:t('Пример','Example')})[syntax]||syntax
  return `<div class="codebox"><div class="codehead">${title}<button class="copy">${icon('copy',16)}${t('Копировать','Copy')}</button></div><pre class="${syntax}"><code>${code}</code></pre></div>`
 })
}
function readLesson(){
 const src=join(root,"docs",lang,file)
 const html=execFileSync("pandoc",[src,"--from=gfm+raw_html","--to=html5","--wrap=none","--syntax-highlighting=none"],{encoding:"utf8"}).replaceAll("\r","")
 const title=html.match(/<h1[^>]*>(.*?)<\/h1>/)[1].replace(/^\d+\.\s*/,'')
 let body=html.split('\n').slice(2).join('\n').trim()
 const task=body.match(/^<blockquote>\s*<p><strong>.*?<\/strong> \/ <a href="#(.*?)">(.*?)<\/a><\/p>\s*<\/blockquote>/)
 if(task)body=body.slice(task[0].length).trim()
 const split=body.lastIndexOf("<hr />")
 const nav=split>=0?body.slice(split+6):""
 if(split>=0)body=body.slice(0,split)
 let start='',lab='',end=''
 if(n===0){
  const firstHeading=body.match(/<h2 [^>]+>.*?<\/h2>/)
  const help=body.slice(0,firstHeading.index)
  const rest=body.slice(firstHeading.index+firstHeading[0].length)
  const sub=t(c?"Как найти общие слова":"Как убрать повторы",c?"Finding words in common":"Removing duplicate orders")
  body=`<h2 id="${task[1]}">${sub}</h2>`+rest.trim().replace(/^<p>.*?<\/p>\s*/,'')
  body=body.replace(/<details>/,()=>help+'<details>')
  const original=t(c?"Исходный запрос и текст статьи":"Исходный список заказов",c?"Original query and article":"Original list of orders")
  body=body.replace(/<pre [\s\S]*?<\/pre>/,pre=>`<details><summary>${original}</summary>${pre}</details>`)
 }else{
  if(task)start=`<a class="jump" href="#${task[1]}">${icon('down',18)}${task[2]}</a>`
  const headers=Array.from(body.matchAll(/<h2 id="([^"]*)">(.*?)<\/h2>/g))
  if(file==='notebooks.md')body=body.replace(/^<p><a href="#/,'<p class="quickLinks"><a href="#')
  if(headers.length>1){
   lab=`<section class="poster"><h3>${t("В этой главе","In this chapter")}</h3>`+headers.map(([,a,h])=>`<a href="#${a}">${h}</a>`).join('\n')+'</section>'
  }
 }
 if(nav){
  const first=nav.match(/<a href="([^"]+)">(.+?)<\/a>/)
  const extra=Array.from(nav.slice(nav.lastIndexOf('<p>')).matchAll(/<a href="([^"]+)">(.+?)<\/a>/g))
  if(!c&&n===3)body+='<hr />'+nav.slice(0,nav.lastIndexOf('<p>'))
  else if(first&&n<count)end=`<a class="nextLink" href="${linkTo(first[1])}">${first[2]}${icon("next",22)}</a>`
  if(extra.length>2)body+='<p>'+extra[2][0]+'</p>'
  if(extra.length&&extra[0][1]!==first?.[1]&&!extra[0][1].startsWith('.'))end=`<a class="prevLink" href="${linkTo(extra[0][1])}">${icon("back",20)}${extra[0][2]}</a>`+end
 }
 const supplemental=html.split('\n')[1].match(/<a href="\.\.\/\.\.\/lab\/[^"]+">.+?<\/a>/)?.[0]
 if(supplemental)start=markup('<p class="more">'+supplemental+'</p>')+start
 const indicator=n<count?t(`Глава ${n+1} из ${count}`,`Chapter ${n+1} of ${count}`):t("Дополнительно","Extra reading")
 const content=n===0?front(title,true)+front(title,false):`<section class="chapterTitle"><div class="headNote"><span>${indicator}</span>${n<count?indexMap():""}</div><h1>${title}</h1>${start}</section>`
 const lesson=`${content}
<div class="bodySplit">
<div class="reading">
<div class="article">${markup(body)}</div>
${end?`<div class="navEnd">${end}</div>`:''}
<footer><a href="${sourceLink()}" target="_blank" rel="noopener">${icon('git',17)}${t('Открыть на GitHub','Read on GitHub')}${icon('open',15)}</a></footer>
</div>${lab}</div>`
 return {title,lesson}
}
function buildPage(){
 const {title,lesson}=readLesson()
 const plain=title.replace(/<[^>]+>/g,'')
 const meta=esc(intro[n][Number(en)])
 const pageTitle=esc(file==='notebooks.md'?t('Как запустить блокноты. Вопросы и ответы','Notebook FAQ'):plain)+' | '+course.toUpperCase()+' Engineer Roadmap'
 const modal=`<dialog aria-label="${label()}"><div class="popHeading">${label()}<button class="reset" aria-label="${t('Закрыть','Close')}">${icon('close',24)}</button></div>${index()}<a class="mapLink" href="${map()}">${t("Карта курса","Course map")}${icon("open",17)}</a></dialog>`
 return `<!doctype html>
<html lang="${lang}" data-c="${course}" data-layout="press" data-first="${n===0}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${pageTitle}</title>
<meta name="description" content="${meta}">
<link rel="canonical" href="${canonical(lang)}">
<link rel="alternate" hreflang="ru" href="${canonical('ru')}">
<link rel="alternate" hreflang="en" href="${canonical('en')}">
<link rel="license" href="https://creativecommons.org/licenses/by-sa/4.0/">
<meta property="og:type" content="article">
<meta property="og:title" content="${pageTitle}">
<meta property="og:description" content="${meta}">
<meta property="og:url" content="${canonical(lang)}">
<link rel="stylesheet" href="../../chapter.css?v=2">
<script src="../../chapter.js" defer></script>
${n===0?'<script src="../../exercise.js" defer></script>':''}
<noscript><style>.scene,.board,#all,.copy{display:none}</style></noscript>
</head>
<body>
${topbar()}
<main>
<noscript>${n===0?`<h1>${title}</h1><p>${meta}</p>`:''}<details><summary>${label()}</summary>${index()}</details></noscript>
${lesson}
</main>
${modal}
</body>
</html>`
}
return buildPage()
}

function mapUpdate(lang){
 const en=lang==='en'
 const path=join(output,en?"en":"", "index.html")
 let content=read(path)
 const base=en?'./':'./ru/'
 content=content.replace(/https:\/\/github\.com\/vincere-mori\/[\w-]+\/blob\/main\/docs\/(ru|en)\/([\w.-]+\.md)/g,(url,l,name)=>{
  if(l!==lang || !files.includes(name))throw new Error("Unknown map link "+url)
  return base+slug(name)+"/"
 })
 const label = en ? "Chapters" : "Главы"
 const entries=files.map((f,i)=>`<li><a href="${base}${slug(f)}/">${menu[Number(en)][i]}</a></li>`).join("\n")
 const toc=`<details class="toc"><summary>${label}</summary><ol>\n${entries}\n</ol></details>`
 content=content.replace(/<noscript>[\s\S]*?<\/noscript>/,`<noscript><style>main,#zoom{display:none}</style></noscript>`)
 content=content.replace(/\n<details class="toc">[\s\S]*?<\/details>\n/,"\n")
 content=content.replace("</main>",()=>`</main>\n${toc}`)
 content=content.replace(/map\.css\?v=\d+/,"map.css?v=3").replace(/map\.js\?v=\d+/,"map.js?v=3")
 write(path,content)
}

const urls=[site,site+"en/"]
for (const lang of ["ru","en"]){
  for (const [n,file] of files.entries()){
    const html=page(lang,n)
    write(join(output,lang,slug(file),"index.html"), html)
    urls.push(site+lang+"/"+slug(file)+"/")
  }
  mapUpdate(lang)
}
write(join(output,"sitemap.xml"),`<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map(url=>'  <url><loc>'+url+'</loc></url>').join("\n")}
</urlset>`)
console.log(repo,urls.length,"pages")
