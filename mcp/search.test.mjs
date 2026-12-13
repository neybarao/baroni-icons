import {test} from 'node:test';import assert from 'node:assert/strict';import {searchIcons} from './search.mjs';
const rows=[{name:'location-edit',keys:'pin pencil',category:'Navigation'},{name:'location',keys:'pin map',category:'Navigation'}];
test('exact match first',()=>assert.equal(searchIcons(rows,'location-edit')[0].name,'location-edit'));
test('keyword match',()=>assert.equal(searchIcons(rows,'pencil')[0].name,'location-edit'));
test('no invented names',()=>assert.deepEqual(searchIcons(rows,'unicorn'),[]));

test('Portuguese intent',()=>assert.equal(searchIcons(rows,'editar')[0].name,'location-edit'));
test('accent normalization',()=>assert.ok(searchIcons(rows,'localização').length));
test('limit',()=>assert.equal(searchIcons(rows,'pin',1).length,1));
