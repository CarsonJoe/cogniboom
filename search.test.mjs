import assert from "node:assert/strict";
import fs from "node:fs";
import {decodeIndex, dot} from "./search.js";

const stories = JSON.parse(fs.readFileSync("data/index.json"));
const bytes = Uint8Array.from(fs.readFileSync("data/vectors.bin")).buffer;
const vectors = await decodeIndex(stories,bytes);
assert.equal(vectors.size,stories.length);
for (const v of vectors.values()) assert(Math.abs(dot(v,v)-1)<1e-5);
await assert.rejects(decodeIndex(stories,bytes.slice(1)));
await assert.rejects(decodeIndex(stories.toReversed(),bytes));
stories[0].title += " edit";
await assert.rejects(decodeIndex(stories,bytes));
console.log("Vector alignment and stale-index checks passed");

// Simulate the full browser index without adding records to the ledger.
const {docText} = await import("./search.js");
const corpus = Array.from({length:10000},(_,i)=>({...stories[i%stories.length],id:String(i)}));
const payload = new Uint8Array(32 + 384*corpus.length);
const metadata = ["mini-v1:751bff37182d3f1213fa05d7196b954e230abad9",corpus.map(e=>[e.id,docText(e)])];
payload.set(new Uint8Array(await crypto.subtle.digest("SHA-256",new TextEncoder().encode(JSON.stringify(metadata)))));
for(let i=0;i<corpus.length;i++) payload[32+384*i+i%384]=127;
const large = await decodeIndex(corpus,payload.buffer);
assert.equal(large.size,10000);
assert.equal([...large.values()].filter(v=>dot(v,large.get("0"))>0.99).length,27);
console.log("10,000 synthetic vectors decoded and searched");
