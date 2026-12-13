export function searchIcons(records, query, limit=12) {
 const normalize = s => String(s).toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu,'').replace(/[^a-z0-9]+/g,' ').trim();
 const q=normalize(query); if(!q)return [];
 const aliases = {
 delete:['trash','remove','bin'], trash:['delete','remove','bin'],
 edit:['pencil','modify','write'], pencil:['edit','write'],
 location:['map','pin','place'], pin:['location','map'],
 money:['finance','currency','cash','payment'], finance:['money','chart','bank'],
 ai:['artificial intelligence','robot','sparkles','brain'],
 search:['find','magnify','lookup'], settings:['gear','preferences','configuration'],
 usuario:['user','person','profile'], dinheiro:['money','cash','currency'],
 editar:['edit','pencil'], excluir:['delete','trash','remove'],
 relogio:['clock','time','history'], localizacao:['location','pin','map'],
 };
 const tokens=q.split(' ');
 const expanded=[...new Set(tokens.flatMap(t=>aliases[t]||[]).flatMap(t=>t.split(' ')))].filter(t=>!tokens.includes(t));
 return records.map(r=>{const n=normalize(r.name), k=normalize(Array.isArray(r.keys)?r.keys.join(' '):r.keys), c=normalize(r.category);
 const score=(n===q?100:0)+tokens.reduce((s,t)=>s+(n.split(' ').includes(t)?12:k.split(' ').includes(t)?6:c.split(' ').includes(t)?2:0),0)+expanded.reduce((s,t)=>s+(n.split(' ').includes(t)?4:k.split(' ').includes(t)?2:0),0);
 return {name:r.name,category:r.category,keys:r.keys,score};}).filter(r=>r.score>0).sort((a,b)=>b.score-a.score||a.name.localeCompare(b.name)).slice(0,limit);
}
