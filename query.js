// Search syntax: "key:value" filters plus free text, e.g. `d:physics kind:discovery s>=4 v:reviewed quantum error correction`.
export const AI_LED = new Set(["major", "autonomous"]);
export const LADDER = ["claim", "corroborated", "documented", "reviewed", "replicated"];  // v:X means X or better
export const BREAKTHROUGH = new Set(["discovery", "capability"]);
const KEYS = { d: "domain", domain: "domain", k: "kind", kind: "kind", v: "v", verified: "v", ready: "ready",
               ai: "ai", by: "by", after: "after", before: "before", s: "sig", sig: "sig", mag: "sig", m: "sig",
               sim: "sim", id: "id" };

export function parse(q) {
  const f = { text: [] };
  for (const tok of String(q).trim().split(/\s+/).filter(Boolean)) {
    const m = tok.match(/^(\w+)(>=|:|>)(.+)$/), k = m && KEYS[m[1].toLowerCase()];
    if (!k) f.text.push(tok);
    else if (k === "sig") f.sig = +m[3] + (m[2] === ">" ? 1 : 0);  // s:3 and s>=3 both mean 3+
    else f[k] = k === "sim" || k === "id" ? m[3] : m[3].toLowerCase();
  }
  f.text = f.text.join(" ");
  return f;
}

export const foundBy = (e) => e.found_by || ["owner"];
const any = (list, test) => String(list).split(",").filter(Boolean).some(test);  // d:math,space = either
const atLeast = (v, min) => (LADDER.includes(min) ? LADDER.indexOf(v) >= LADDER.indexOf(min) : v === min);

export const matches = (e, f) =>
  (!f.id || e.id === f.id) &&
  (!f.domain || any(f.domain, (d) => String(e.domain).toLowerCase().startsWith(d))) &&
  (!f.kind || any(f.kind, (k) => (k.startsWith("breakthrough") ? BREAKTHROUGH.has(e.kind) : String(e.kind).startsWith(k)))) &&
  (!f.v || atLeast(e.verification, f.v)) &&
  (!f.ready || String(e.readiness).startsWith(f.ready)) &&
  (!f.ai || (f.ai === "led" ? AI_LED.has(e.ai_role) : e.ai_role === f.ai)) &&
  (!f.by || (f.by === "scout" ? !foundBy(e).includes("owner") : foundBy(e).includes(f.by))) &&
  (!f.sig || (e.significance || 0) >= f.sig) &&
  (!f.after || e.date >= f.after) &&
  (!f.before || e.date < f.before);

// Dates are UTC calendar days. The lower bound is inclusive, the upper exclusive.
const DAY_MS = 86400000;
export function rollingStart(days, now = Date.now()) {
  return new Date(now - (days - 1) * DAY_MS).toISOString().slice(0,10);
}

export function comparisonRange(start, end, filters) {
  const lower = Date.parse(filters.after), upper = Date.parse(filters.before);
  const from = Number.isFinite(lower) ? Math.max(start,lower) : start;
  const to = Number.isFinite(upper) ? Math.min(end,upper) : end;
  const days = Math.max(0, Math.floor((to - from) / (2 * DAY_MS)));
  return {from, to, days, firstEnd:from + days*DAY_MS, lastStart:to - days*DAY_MS};
}

export function domainChange(entries, range) {
  let a = 0, b = 0;
  for (const e of entries) {
    const t = Date.parse(e.date);
    if (t >= range.from && t < range.firstEnd) a++;
    if (t >= range.lastStart && t < range.to) b++;
  }
  return {a, b, ch: a ? Math.round(100*(b-a)/a) : null};
}
