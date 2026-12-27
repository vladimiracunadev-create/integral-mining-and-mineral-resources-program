"use strict";
const c=window.CURRICULUM;
const $=id=>document.getElementById(id);
const norm=s=>String(s??"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase();
function el(tag,text,cls){const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;}
function addOption(select,value,label){const o=el("option",label);o.value=value;select.appendChild(o);}
function link(label,href){const a=el("a",label,"link");a.href=href;return a;}
function stat(n,label){const d=el("div",undefined,"stat");d.append(el("strong",String(n)),el("span",label));return d;}
document.title=c.title;
$("program").textContent=c.title;
$("scope").textContent=c.scope;
$("stats").append(stat(c.totals.blocks,"bloques"),stat(c.totals.lessons,"clases preliminares"),stat(c.roles.length,"rutas"),stat("0.1.0","versión"));
c.roles.forEach((r,i)=>addOption($("role"),String(i),r.name));
c.blocks.forEach(b=>addOption($("block"),b.id,b.id+" · "+b.title));
function render(){
 const q=norm($("search").value.trim()), role=$("role").value, block=$("block").value;
 const allowed=role===""?null:new Set(c.roles[Number(role)].block_ids);
 const root=$("blocks");root.replaceChildren();let n=0,m=0;
 for(const b of c.blocks){
  if(block&&block!==b.id||allowed&&!allowed.has(b.id))continue;
  const blockMatch=norm(b.id+" "+b.title).includes(q);
  const ls=b.lessons.filter(l=>!q||blockMatch||norm(l.id+" "+l.title).includes(q));
  if(!ls.length)continue;n++;m+=ls.length;
  const card=el("details",undefined,"block");card.open=!!q||!!block;
  const summary=el("summary");summary.append(el("span",b.id,"sub"),el("strong",b.title),el("span",ls.length+" / "+b.lesson_count+" clases","count"));card.append(summary);
  const content=el("div",undefined,"block-content");content.append(link("Abrir índice del bloque","../"+b.path));
  const ul=el("ul",undefined,"lesson-list");
  for(const l of ls){const li=el("li");li.append(el("span",l.id,"sub"),link(l.title,"../"+l.path),el("span",l.status==="preliminary"?"Preliminar":l.status,"status"));ul.append(li);}
  content.append(ul);card.append(content);root.append(card);
 }
 $("results").textContent=n+" bloques y "+m+" clases coincidentes.";
 if(!n)root.append(el("p","No hay coincidencias. Modifica los filtros.","empty"));
}
for(const id of ["search","role","block"]){$(id).addEventListener(id==="search"?"input":"change",render);}
function showTab(name){
 for(const s of ["catalog","roles","glossary","sources"])$(s).hidden=s!==name;
 for(const b of document.querySelectorAll("[data-tab]"))b.setAttribute("aria-pressed",String(b.dataset.tab===name));
}
for(const b of document.querySelectorAll("[data-tab]"))b.addEventListener("click",()=>showTab(b.dataset.tab));
for(const [i,r] of c.roles.entries()){
 const a=el("article",undefined,"card");a.append(el("h3",r.name),el("p",r.level),el("p",r.block_ids.join(" · "),"sub"));
 const button=el("button","Ver clases de esta ruta");button.type="button";button.addEventListener("click",()=>{$("role").value=String(i);$("block").value="";$("search").value="";showTab("catalog");render();});
 a.append(button);$("roleCards").append(a);
}
function renderTerms(){const q=norm($("termSearch").value);$("terms").replaceChildren();for(const g of c.glossary){if(!norm(g.term+" "+g.simple+" "+g.formal).includes(q))continue;const a=el("article",undefined,"card");a.append(el("h3",g.term),el("p",g.simple),el("p",g.formal,"formal"));$("terms").append(a);}if(!$("terms").children.length)$("terms").append(el("p","Sin coincidencias."));}
$("termSearch").addEventListener("input",renderTerms);renderTerms();
for(const s of c.sources){const a=el("article",undefined,"card");a.append(el("h3",s.name),el("p",s.use),el("p","Bloques: "+s.block_ids.join(", "),"sub"));$("sourceCards").append(a);}
render();
