import {test} from 'node:test';import assert from 'node:assert/strict';import {resolve,validate,candidate} from '../lib/resolve.mjs';
test('redirect candidate',async()=>{let n=0;const r=await resolve('https://maps.app.goo.gl/example',async()=>++n===1?new Response(null,{status:302,headers:{location:'https://www.google.com/maps/place/Test+Venue'}}):new Response(null));assert.equal(r.name,'Test Venue');assert.equal(r.requires_independent_branch_verification,true);});
test('reject external redirect',async()=>assert.rejects(resolve('https://share.google/example',async()=>new Response(null,{status:302,headers:{location:'https://example.com'}}))));
test('generic map unresolved',()=>assert.equal(candidate(validate('https://www.google.com/maps')).status,'unresolved'));
test('place id',()=>assert.equal(candidate(validate('https://www.google.com/maps/search/?query_place_id=abc')).place_id,'abc'));
test('reject credentials',()=>assert.throws(()=>validate('https://user@google.com/maps')));
