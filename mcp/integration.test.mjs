import {test} from 'node:test';
import assert from 'node:assert/strict';
import {createServer} from 'node:http';
import {Client} from '@modelcontextprotocol/sdk/client/index.js';
import {StdioClientTransport} from '@modelcontextprotocol/sdk/client/stdio.js';
import {fileURLToPath} from 'node:url';
test('MCP client discovers and retrieves real catalog entries',async()=>{
 const fixture=createServer((req,res)=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify([{name:'folder',category:'Files',keys:'directory',variants:{line:'<path d="M3 3H21V21H3Z"/>'}}]));});
 await new Promise(resolve=>fixture.listen(0,'127.0.0.1',resolve));
 const client=new Client({name:'baroni-test',version:'1.0.0'});
 try{
 await client.connect(new StdioClientTransport({command:process.execPath,args:[fileURLToPath(new URL('./server.mjs',import.meta.url))],env:{...process.env,BARONI_CATALOG_BASE:'http://127.0.0.1:'+fixture.address().port+'/'}}));
 const tools=await client.listTools();assert.equal(tools.tools.length,3);
 const found=await client.callTool({name:'search_icons',arguments:{query:'directory'}});assert.equal(JSON.parse(found.content[0].text)[0].name,'folder');
 const icon=await client.callTool({name:'get_icon',arguments:{name:'folder',style:'line'}});assert.match(JSON.parse(icon.content[0].text).svg,/<svg/);
 const missing=await client.callTool({name:'get_icon',arguments:{name:'nonexistent'}});assert.equal(missing.isError,true);
 const categories=await client.callTool({name:'list_categories',arguments:{}});assert.equal(JSON.parse(categories.content[0].text).Files,1);
 }finally{await client.close();await new Promise(resolve=>fixture.close(resolve));}
});
