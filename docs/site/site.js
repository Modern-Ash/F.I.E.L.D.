"use strict";
const data = JSON.parse(document.getElementById("field-data").textContent);
const labels = {
  en:{home:"Overview",stages:"Stages",artifacts:"Artifacts",guides:"Guides and reference",templates:"Templates",search:"Search documentation",placeholder:"Stages, artifacts, guides…",language:"Español",intro:"Explore the workflow, decision gates and working documents of F.I.E.L.D.",start:"Start with a stage",inputs:"Inputs",outputs:"Artifacts produced",gate:"Human decision",next:"Next stage",previous:"Previous stage",template:"Open stage template",source:"View Markdown source",flow:"Artifact flow and handoffs",board:"Interactive workflow board",note:"Stage outputs come from the proposed contracts. Input mappings are guidance. Approval remains with the named human owner.",request:"Request and approved context",optional:"Optional from earlier work",noresults:"No matching pages",unknown:"Page not found",back:"Return to overview",docs:"Documentation",stage:"Stage",artifact:"Artifact",copy:"Copy Mermaid",copied:"Copied",copyfail:"Copy unavailable"},
  es:{home:"Visión general",stages:"Etapas",artifacts:"Artefactos",guides:"Guías y referencia",templates:"Plantillas",search:"Buscar documentación",placeholder:"Etapas, artefactos, guías…",language:"English",intro:"Explorá el workflow, las decisiones y los documentos de trabajo de F.I.E.L.D.",start:"Empezar por una etapa",inputs:"Entradas",outputs:"Artefactos producidos",gate:"Decisión humana",next:"Etapa siguiente",previous:"Etapa anterior",template:"Abrir plantilla de etapa",source:"Ver fuente Markdown",flow:"Flujo de artefactos y handoffs",board:"Panel interactivo del workflow",note:"Las salidas provienen de los contratos propuestos. Las entradas son orientación. La aprobación corresponde al responsable humano designado.",request:"Solicitud y contexto autorizado",optional:"Opcional de trabajo anterior",noresults:"Sin resultados",unknown:"Página no encontrada",back:"Volver a la visión general",docs:"Documentación",stage:"Etapa",artifact:"Artefacto",copy:"Copiar Mermaid",copied:"Copiado",copyfail:"No se pudo copiar"}
};
Object.assign(labels.en,{handoff:"Handoff",sender:"Sender",recipient:"Recipient",action:"Next action",authority:"Decision authority",returnPath:"Return path"});
Object.assign(labels.es,{handoff:"Handoff",sender:"Emisor",recipient:"Receptor",action:"Siguiente acción",authority:"Autoridad",returnPath:"Ruta de retorno"});
const main = document.getElementById("main");
const nav = document.getElementById("navigation");
const search = document.getElementById("search");
const results = document.getElementById("results");
const language = document.getElementById("language");
const repo = "https://github.com/Modern-Ash/F.I.E.L.D./blob/main/";
const stems = {F:"F-frame",I:"I-investigate",E:"E-engineer",L:"L-launch",D:"D-deliver"};
const escapeHtml = value => String(value).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const esc = escapeHtml;
const link = (route, title, cls="") => '<a class="'+cls+'" href="#/'+esc(route)+'">'+esc(title)+'</a>';
const artifact = id => data.artifacts.find(a=>a.id===id);
const stage = id => data.stages.find(s=>s.id===id);
function current(){
  const raw = location.hash.startsWith("#/") ? location.hash.slice(2) : "en/home";
  const [route, query=""] = raw.split("?");
  return {route, lang:route.startsWith("es/")?"es":"en", section:new URLSearchParams(query).get("section")};
}
function group(title, items){return '<div class="nav-group"><span class="nav-title">'+esc(title)+'</span>'+items+'</div>';}
function navLink(route,title,active){return '<a class="nav-link" href="#/'+esc(route)+'"'+(route===active?' aria-current="page"':"")+'>'+esc(title)+'</a>';}
function navigation(lang,route){
  const t=labels[lang], p=lang+"/";
  let out=navLink(p+"home",t.home,route);
  out+=group(t.stages,data.stages.map(s=>navLink(p+"stages/"+s.id,s.id+" · "+s.labels[lang],route)).join(""));
  out+=group(t.artifacts,data.stages.map(s=>{
    const list=data.artifacts.filter(a=>a.stage===s.id);
    return '<details'+(route.startsWith(p+"artifacts/")&&list.some(a=>route.endsWith("/"+a.id))?" open":"")+'><summary>'+esc(s.id+" · "+s.labels[lang])+'</summary><div class="subnav">'+list.map(a=>navLink(p+"artifacts/"+a.id,a.id,route)).join("")+'</div></details>';
  }).join(""));
  const docs=Object.values(data.pages).filter(x=>x.lang===lang&&x.kind==="doc").sort((a,b)=>a.title.localeCompare(b.title,lang));
  out+=group(t.guides,docs.map(x=>navLink(x.route,x.title,route)).join(""));
  out+=group(t.templates,navLink(p+"templates/index",t.templates,route));
  nav.innerHTML=out;
}
function cardStage(s,lang){
  return '<a class="card stage-card" href="#/'+lang+'/stages/'+s.id+'"><span class="badge">'+s.id+'</span><h3>'+esc(s.labels[lang])+'</h3><div class="gate">'+esc(s.gate.id+" · "+s.gate.labels[lang])+'</div></a>';
}
function artifactCard(a,lang){
  return '<a class="card" href="#/'+lang+'/artifacts/'+esc(a.id)+'"><span class="id">'+esc(a.id)+'</span><p>'+esc(a.labels[lang])+'</p></a>';
}
function home(lang){
  const t=labels[lang];
  return '<div class="eyebrow">F.I.E.L.D.</div><h1>'+esc(t.home)+'</h1><p class="lead">'+esc(t.intro)+'</p>'+
    '<div class="pipeline">'+data.stages.map(s=>cardStage(s,lang)).join("")+'</div>'+
    '<div class="notice">'+esc(t.note)+'</div><div class="actions">'+
    link(lang+"/docs/"+(lang==="en"?"artifact-flow":"flujo-artefactos"),t.flow,"action")+
    '<a class="action" href="diagrams/field-board.html">'+esc(t.board)+'</a></div>';
}
function stagePage(lang,id){
  const t=labels[lang], s=stage(id);
  if(!s)return null;
  const g=data.guidance[id];
  const idx=data.stages.findIndex(x=>x.id===id);
  let inputs=data.inputs[id].map(raw=>{
    const optional=raw.endsWith("?"), aid=optional?raw.slice(0,-1):raw;
    return '<li>'+link(lang+"/artifacts/"+aid,aid)+(optional?" · "+esc(t.optional):"")+'</li>';
  }).join("");
  if(id==="F")inputs="<li>"+esc(t.request)+"</li>"+inputs;
  return '<div class="eyebrow">'+esc(t.stage+" "+(idx+1)+" / "+data.stages.length)+'</div><h1>'+esc(id+" · "+s.labels[lang])+'</h1>'+
    '<p class="lead">'+esc(g.work[lang])+'</p>'+
    '<div class="gate"><b>'+esc(t.gate+" · "+s.gate.id+" · "+s.gate.labels[lang])+'</b><p>'+esc(g.gateQuestion[lang])+'</p></div>'+
    '<h2>'+esc(t.inputs)+'</h2><ul>'+inputs+'</ul><h2>'+esc(t.outputs)+'</h2><div class="cards">'+
    data.artifacts.filter(a=>a.stage===id).map(a=>artifactCard(a,lang)).join("")+'</div>'+
    '<h2>'+esc(t.handoff)+'</h2><dl class="content">'+
    [["sender",t.sender],["recipient",t.recipient],["next",t.action],["authority",t.authority]].map(([k,label])=>'<dt><b>'+esc(label)+'</b></dt><dd>'+esc(g.handoff[k][lang])+'</dd>').join("")+'</dl>'+
    (g.loop?'<p class="notice">'+esc(t.returnPath+" · "+g.loop.label[lang])+' → '+link(lang+"/stages/"+g.loop.to,g.loop.to)+'</p>':"")+
    '<div class="actions">'+link(lang+"/templates/"+stems[id],t.template,"action")+'</div>'+
    '<p class="notice">'+esc(t.note)+'</p><div class="actions">'+
    (idx>0?link(lang+"/stages/"+data.stages[idx-1].id,t.previous,"action"):"")+
    (idx<data.stages.length-1?link(lang+"/stages/"+data.stages[idx+1].id,t.next,"action"):"")+'</div>';
}
function sourceFooter(page,lang){
  if(!page.source)return "";
  return '<div class="source"><a href="'+repo+page.source.split("/").map(encodeURIComponent).join("/")+'" target="_blank" rel="noopener">'+esc(labels[lang].source)+'</a> · <code>'+esc(page.source)+'</code></div>';
}
function render(){
  const {route,lang,section}=current(), t=labels[lang], page=data.pages[route];
  document.documentElement.lang=lang;
  document.title="F.I.E.L.D. · "+(page?.title||t.home);
  document.querySelector(".brand").href="#/"+lang+"/home";
  language.textContent=t.language;
  language.href="#/"+(page?.other||(lang==="en"?"es":"en")+"/home");
  document.getElementById("search-label").textContent=t.search;
  document.querySelector(".skip").textContent=lang==="en"?"Skip to content":"Saltar al contenido";
  search.placeholder=t.placeholder;search.value="";results.innerHTML="";
  nav.setAttribute("aria-label",t.docs);
  navigation(lang,route);
  if(route===lang+"/home")main.innerHTML=home(lang);
  else if(page?.kind==="stage")main.innerHTML=stagePage(lang,page.stage)||"";
  else if(page){
    const kind=page.kind==="artifact"?t.artifact:page.kind==="template"?t.templates:t.docs;
    const crumb=page.kind==="artifact"?link(lang+"/stages/"+page.stage,t.stage+" "+page.stage):link(lang+"/home",t.home);
    main.innerHTML='<div class="crumb">'+crumb+' / '+esc(kind)+'</div><article class="content">'+page.html+'</article>'+sourceFooter(page,lang);
    main.querySelectorAll("pre code.language-mermaid").forEach(code=>{
      const button=document.createElement("button");button.className="copy";button.textContent=t.copy;
      button.addEventListener("click",async()=>{try{await navigator.clipboard.writeText(code.textContent);button.textContent=t.copied;}catch{button.textContent=t.copyfail;}});
      code.parentElement.before(button);
    });
  }else main.innerHTML='<h1>'+esc(t.unknown)+'</h1>'+link(lang+"/home",t.back);
  if(section){
    const el=document.getElementById(section);
    if(el)el.scrollIntoView(); else window.scrollTo(0,0);
  }else window.scrollTo(0,0);
}
function normalize(s){return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"");}
search.addEventListener("input",()=>{
  const {lang}=current(), q=normalize(search.value.trim()), t=labels[lang];
  if(!q){results.innerHTML="";return;}
  const matches=Object.values(data.pages).filter(p=>p.lang===lang&&normalize([p.title,p.route,p.search||""].join(" ")).includes(q))
    .sort((a,b)=>Number(normalize(b.title).includes(q))-Number(normalize(a.title).includes(q))).slice(0,12);
  results.innerHTML=matches.length?matches.map(p=>link(p.route,p.title,"result")).join(""):'<p class="muted">'+esc(t.noresults)+'</p>';
});
search.addEventListener("keydown",e=>{if(e.key==="Enter"){const first=results.querySelector("a");if(first)first.click();}});
document.querySelector(".skip").addEventListener("click",e=>{e.preventDefault();main.focus();});
window.addEventListener("hashchange",render);
render();
