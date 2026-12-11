// node query.test.mjs
import assert from "node:assert/strict";
import { parse, matches } from "./query.js";

assert.deepEqual(parse("d:Phys s>=3 ai:led quantum  error"), { text: "quantum error", domain: "phys", sig: 3, ai: "led" });
assert.equal(parse("s>3").sig, 4);
assert.equal(parse("mag:2").sig, 2);                                          // old syntax still works
assert.equal(parse("https://x.com/a e=mc2").text, "https://x.com/a e=mc2");  // unknown keys stay free text
assert.equal(parse("sim:2026-12-10-Some-Id").sim, "2026-12-10-Some-Id");     // ids keep their case
assert.equal(parse("id:thread-X").id, "thread-X");

const e = { id: "a", kind: "discovery", domain: "Physics", ai_role: "major", date: "2026-05-01", significance: 4,
            verification: "reviewed", readiness: "adopted-field", found_by: ["owner", "agy"] };
assert.ok(matches(e, parse("d:phys kind:disc ai:led s:4 by:owner by:agy after:2026-01 before:2026-06")));
assert.ok(matches(e, parse("v:documented")) && matches(e, parse("v:reviewed")) && !matches(e, parse("v:replicated")));
assert.ok(!matches(e, parse("v:disputed")) && matches({ ...e, verification: "disputed" }, parse("v:disputed")));
assert.ok(matches(e, parse("ready:adopted")) && !matches(e, parse("ready:research")));
assert.ok(!matches(e, parse("s:5")) && !matches(e, parse("by:scout")) && !matches(e, parse("id:b")));
assert.ok(matches({ ...e, found_by: ["codex"] }, parse("by:scout")));
assert.ok(matches(e, parse("kind:breakthroughs")) && !matches({ ...e, kind: "release" }, parse("kind:breakthrough")));
assert.ok(matches(e, parse("d:math,phys kind:release,disc")) && !matches(e, parse("d:math,space")));
console.log("ok");
