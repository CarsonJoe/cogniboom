// node query.test.mjs
import assert from "node:assert/strict";
import { parse, matches, magnitude } from "./query.js";

assert.deepEqual(parse("d:Phys mag>=3 ai:led quantum  error"), { text: "quantum error", domain: "phys", mag: 3, ai: "led" });
assert.equal(parse("mag>3").mag, 4);
assert.equal(parse("m:2").mag, 2);
assert.equal(parse("https://x.com/a e=mc2").text, "https://x.com/a e=mc2");  // unknown keys stay free text
assert.equal(parse("sim:2026-12-10-Some-Id").sim, "2026-12-10-Some-Id");     // ids keep their case

const e = { domain: "Physics", stage: "peer_reviewed", ai_role: "major", date: "2026-05-01",
            rubric: { novelty: 2, scope: 1, evidence: 2, reach: 0 } };
assert.equal(magnitude(e), 3);
assert.equal(magnitude({ rubric: { novelty: 2, scope: 2, evidence: 2, reach: 2 } }), 5);
assert.equal(magnitude({ rubric: { novelty: 0, scope: 0, evidence: 0, reach: 1 } }), 1);
assert.ok(matches(e, parse("d:phys ai:led mag:3 by:owner after:2026-01 before:2026-06")));
assert.ok(!matches(e, parse("mag:4")));
assert.ok(!matches(e, parse("by:scout")));
assert.ok(matches({ ...e, found_by: "codex" }, parse("by:scout")));
console.log("ok");
