// Search syntax: "key:value" filters plus free text, e.g. `d:physics mag>=3 ai:led quantum error correction`.
export const AI_LED = new Set(["major", "autonomous"]);
const KEYS = { d: "domain", domain: "domain", stage: "stage", ai: "ai", by: "by", after: "after", before: "before",
               m: "mag", mag: "mag", sim: "sim" };

export function parse(q) {
  const f = { text: [] };
  for (const tok of String(q).trim().split(/\s+/).filter(Boolean)) {
    const m = tok.match(/^(\w+)(>=|:|>)(.+)$/), k = m && KEYS[m[1].toLowerCase()];
    if (!k) f.text.push(tok);
    else if (k === "mag") f.mag = +m[3] + (m[2] === ">" ? 1 : 0);  // mag:3 and mag>=3 both mean 3+
    else f[k] = k === "sim" ? m[3] : m[3].toLowerCase();
  }
  f.text = f.text.join(" ");
  return f;
}

// Magnitude is computed from the rubric (4 criteria, 0-2 each), never typed in: 1 + floor(sum / 2), so 5 needs a perfect 8.
export const RUBRIC = ["novelty", "scope", "evidence", "reach"];
export const magnitude = (e) =>
  e.rubric ? 1 + Math.floor(RUBRIC.reduce((s, k) => s + (+e.rubric[k] || 0), 0) / 2) : +e.magnitude || 1;

export const foundBy = (e) => e.found_by || "owner";

export const matches = (e, f) =>
  (!f.domain || String(e.domain).toLowerCase().startsWith(f.domain)) &&
  (!f.stage || String(e.stage).startsWith(f.stage)) &&
  (!f.ai || (f.ai === "led" ? AI_LED.has(e.ai_role) : e.ai_role === f.ai)) &&
  (!f.by || (f.by === "scout" ? foundBy(e) !== "owner" : foundBy(e) === f.by)) &&
  (!f.mag || magnitude(e) >= f.mag) &&
  (!f.after || e.date >= f.after) &&
  (!f.before || e.date < f.before);
