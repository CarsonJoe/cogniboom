// Keep the document format and model revision in sync with semantic.py.
const revision = "751bff37182d3f1213fa05d7196b954e230abad9";
const dimensions = 384;
export const docText = e => `${e.title}. ${e.summary} ${e.kind} ${e.domain}`;

export async function decodeIndex(all, bytes) {
  const manifest = ["mini-v1:" + revision, all.map(e => [e.id, docText(e)])];
  const hash = new Uint8Array(await crypto.subtle.digest("SHA-256",
    new TextEncoder().encode(JSON.stringify(manifest))));
  if (bytes.byteLength !== 32 + dimensions * all.length ||
      !hash.every((x,i) => x === new Uint8Array(bytes,0,32)[i])) throw Error("Search index out of date");
  const vectors = new Map();
  all.forEach((e,i) => {
    const row = new Int8Array(bytes,32 + i*dimensions,dimensions);
    const length = Math.sqrt(row.reduce((s,x) => s + x*x,0));
    if (!length) throw Error("Empty vector");
    vectors.set(e.id, Float32Array.from(row, x => x / length));
  });
  return vectors;
}

let index, model;
export function storyVectors(all) {
  index ??= fetch("data/vectors.bin").then(r => {
    if (!r.ok) throw Error("Index unavailable");
    return r.arrayBuffer();
  }).then(bytes => decodeIndex(all,bytes)).catch(err => { index = null; throw err; });
  return index;
}

export async function queryVector(text) {
  model ??= import("https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1/dist/transformers.min.js")
    .then(({pipeline,env}) => {
      env.allowLocalModels = false;
      return pipeline("feature-extraction","Xenova/all-MiniLM-L6-v2",{ revision, dtype:"q8" });
    }).catch(err => { model = null; throw err; });
  const embed = await model;
  return (await embed(text,{ pooling:"mean", normalize:true })).data;
}

export function dot(a,b) {
  let score = 0;
  for (let i=0;i<dimensions;i++) score += a[i]*b[i];
  return score;
}
