#!/usr/bin/env node
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { z } from 'zod';
import { searchIcons } from './search.mjs';
const base=process.env.BARONI_CATALOG_BASE || 'https://www.neybarao.com/baroni-icons/';
let cache, expires=0;
async function catalog(){if(cache&&Date.now()<expires)return cache;const res=await fetch(base+'catalog.json',{signal:AbortSignal.timeout(15000)});if(!res.ok)throw Error('Catalog unavailable: '+res.status);const data=await res.json();if(!Array.isArray(data))throw Error('Invalid catalog');cache=data;expires=Date.now()+300000;return cache;}
const server=new McpServer({name:'baroni-icons',version:'0.1.0'});
const reply=data=>({content:[{type:'text',text:JSON.stringify(data)}]});
server.tool('search_icons','Find existing icons by name, keywords or category',{query:z.string().min(1),limit:z.number().int().min(1).max(50).default(12)},async ({query,limit})=>reply(searchIcons(await catalog(),query,limit)));
server.tool('get_icon','Get exact icon SVG and usage metadata',{name:z.string(),style:z.enum(['line','filled','duotone']).default('line')},async ({name,style})=>{const r=(await catalog()).find(r=>r.name===name);if(!r||!r.variants?.[style])return {isError:true,content:[{type:'text',text:'Unknown icon or style; use search_icons.'}]};return reply({name,style,category:r.category,url:base+'svg/'+style+'/'+encodeURIComponent(name)+'.svg',svg:'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24">'+r.variants[style]+'</svg>'});});
server.tool('list_categories','List catalog categories and counts',{},async()=>{const counts={};for(const r of await catalog())counts[r.category]=(counts[r.category]||0)+1;return reply(counts);});
await server.connect(new StdioServerTransport());
