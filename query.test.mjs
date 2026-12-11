// node query.test.mjs
import assert from "node:assert/strict";
import { parse, matches, magnitude } from "./query.js";

assert.deepEqual(parse("d:Phys mag>=3 ai:led quantum  error"), { text: "quantum error", domain: "phys", mag: 3, ai: "led" });
assert.equal(parse("mag>3").mag, 4);
assert.equal(parse("m:2").mag, 2);
assert.equal(parse("https://x.com/a e=mc2").text, "https://x.com/a e=mc2");  // unknown keys stay free text
assert.equal(parse("sim:2026-12-10-Some-Id").sim, "2026-12-10-Some-Id");     // ids keep their case

const e = { domain: "Physics", stage: "peer_reviewed", ai_role: "major", date: "2026-05-01",
            rubric: { research: 2, applied: 1, adopted: 0, evidence: "verified" } };
assert.equal(magnitude(e), 3);                                                                   // 1 + biggest track
assert.equal(magnitude({ rubric: { research: 4, applied: 0, adopted: 0, evidence: "verified" } }), 5);  // pure research can be historic
assert.equal(magnitude({ rubric: { research: 0, applied: 1, adopted: 4, evidence: "verified" } }), 5);  // so can adoption alone
assert.equal(magnitude({ rubric: { research: 4, applied: 0, adopted: 0, evidence: "claim" } }), 3);     // claims cap at 3
assert.equal(magnitude({ rubric: { research: 4, applied: 0, adopted: 0, evidence: "data" } }), 4);      // unverified data caps at 4
assert.equal(magnitude({ rubric: { research: 0, applied: 0, adopted: 0, evidence: "verified" } }), 1);
assert.ok(matches(e, parse("d:phys ai:led mag:3 by:owner after:2026-01 before:2026-06")));
assert.ok(!matches(e, parse("mag:4")));
assert.ok(!matches(e, parse("by:scout")));
assert.ok(matches({ ...e, found_by: "codex" }, parse("by:scout")));
console.log("ok");
