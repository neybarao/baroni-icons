export function searchIcons(records, query, limit=12) {
 const normalize = s => String(s).toLowerCase().normalize('NFD').replace(/\p{Diacritic}/gu,'').replace(/[^a-z0-9]+/g,' ').trim();
 const q=normalize(query); if(!q)return [];
 const tokens=q.split(' ');
 return records.map(r=>{const n=normalize(r.name), k=normalize(Array.isArray(r.keys)?r.keys.join(' '):r.keys), c=normalize(r.category);
 const score=(n===q?100:0)+tokens.reduce((s,t)=>s+(n.split(' ').includes(t)?12:k.split(' ').includes(t)?6:c.split(' ').includes(t)?2:0),0);
 return {name:r.name,category:r.category,keys:r.keys,score};}).filter(r=>r.score>0).sort((a,b)=>b.score-a.score||a.name.localeCompare(b.name)).slice(0,limit);
}
