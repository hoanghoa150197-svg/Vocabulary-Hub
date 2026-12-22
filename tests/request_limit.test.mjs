import assert from 'node:assert/strict';
import {createHandler} from '../supabase/functions/vh-share/handler.mjs';
const h=createHandler({});
for(const body of ['x'.repeat(4097),'中'.repeat(1400)]){
 const r=await h(new Request('https://example.test',{method:'POST',body}));assert.equal(r.status,413);
}
const r=await h(new Request('https://example.test',{method:'POST',body:new ReadableStream({start(c){c.enqueue(new Uint8Array(3000));c.enqueue(new Uint8Array(2000));c.close()}}),duplex:'half'}));assert.equal(r.status,413);
assert.equal((await h(new Request('https://example.test',{method:'POST',body:'{'}))).status,400);
console.log('PASS request byte limit (ASCII, Unicode, streaming), invalid JSON');
