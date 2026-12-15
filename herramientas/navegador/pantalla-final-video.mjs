#!/usr/bin/env node
/**
 * pantalla-final-video.mjs <videoId> <idDestino> "<fragmento del título del destino>" [--probar]
 * Cambia el elemento "Video" de la pantalla final de <videoId> a "Choose specific video" = <idDestino>.
 * El destino debe ser PÚBLICO (el selector de Studio solo lista esos). Con --probar elige y descarta (no guarda).
 * Lanzar dentro de: flock -w 1800 /tmp/piloto.lock bash -c "node canal-raiz.mjs && node pantalla-final-video.mjs ..."
 * Creado 2026-12-15 (NR: viral Ecuador–Perú → largo Bolivia gas).
 */
const P = "http://127.0.0.1:8777";
const get = async (r, q = {}) => (await fetch(`${P}${r}?${new URLSearchParams(q)}`)).text();
const ev = async (js) => JSON.parse(await get("/eval", { js }));
const d = (ms) => new Promise((r) => setTimeout(r, ms));
const [id, destino, frag] = process.argv.slice(2).filter((a) => a !== "--probar");
const probar = process.argv.includes("--probar");
if (!id || !destino || !frag) { console.error("uso: pantalla-final-video.mjs <id> <idDestino> <fragmento> [--probar]"); process.exit(2); }
const modal = () => ev(`(()=>{const m=document.querySelector('ytve-endscreen-modal');return m?m.innerText.slice(0,1500):''})()`);
await get("/ir", { url: `https://studio.youtube.com/video/${id}/edit` }); await d(10000);
const t = await get("/texto", { max: 400 });
if (/don't have permission|something went wrong/i.test(t)) { console.log("ERROR canal equivocado u Oops"); process.exit(3); }
await get("/clicktexto", { texto: "End screen" }); await d(12000);
let m = await modal();
if (!/Video:/.test(m)) { console.log("ERROR: la pantalla final no tiene elemento Video", m.slice(0, 300)); process.exit(4); }
const yaEsta = await ev(`(()=>{const m=document.querySelector('ytve-endscreen-modal');return !!m && [...m.querySelectorAll('ytve-endscreen-row')].some(r=>/Video:/.test(r.innerText)&&r.innerText.includes(${JSON.stringify(frag)}))})()`);
if (yaEsta) { console.log("YA apuntaba al destino"); await get("/click", { sel: "ytve-endscreen-modal #discard-button >> visible=true" }).catch(() => {}); process.exit(0); }
console.log("elemento", await get("/click", { sel: "ytve-endscreen-editor-preview-overlay-item.resizeable >> visible=true" })); await d(3000);
console.log("radio", await get("/click", { sel: "tp-yt-paper-radio-button#choose-video >> visible=true" })); await d(6000);
// buscar en "tus videos" (mismo método que related-video.mjs)
await get("/escribir", { sel: "ytcp-video-pick-dialog input#search-yours", texto: frag }); await d(4000);
const cards = await ev(`(()=>[...document.querySelectorAll('ytcp-video-pick-dialog ytcp-entity-card')].filter(e=>e.offsetWidth).map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,100)))()`);
console.log("tarjetas", JSON.stringify(cards));
const n = await ev(`(()=>{const c=[...document.querySelectorAll("ytcp-video-pick-dialog ytcp-entity-card")].filter(e=>e.offsetWidth&&(e.innerText||"").trim().startsWith(${JSON.stringify(frag)}));if(c.length!=1)return c.length;c[0].click();return 1})()`);
if (n !== 1) { console.log(`ERROR: el destino dio ${n} coincidencias (¿aún privado?)`); await get("/click", { sel: "ytcp-video-pick-dialog ytcp-icon-button >> visible=true >> nth=0" }).catch(() => {}); await d(1500); await get("/click", { sel: "ytve-endscreen-modal #discard-button >> visible=true" }).catch(() => {}); process.exit(5); }
await d(2500);
const sigue = await ev(`(()=>{const x=document.querySelector("ytcp-video-pick-dialog");return !!(x&&x.offsetWidth)})()`);
if (sigue) await ev(`(()=>{const b=[...document.querySelectorAll("ytcp-video-pick-dialog ytcp-button")].find(e=>e.offsetWidth&&/Save|Select|Done|Guardar/i.test(e.innerText));if(b)b.click();return 1})()`);
await d(4000);
m = await modal();
const ok = m.includes(`Video: ${frag}`) || (m.match(/Video: [^\n]*/g) || []).some((l) => l.includes(frag));
console.log("modal", JSON.stringify((m.match(/Video: [^\n]*/g) || [])));
if (!ok) { console.log("ERROR: no quedó elegido"); await get("/click", { sel: "ytve-endscreen-modal #discard-button >> visible=true" }).catch(() => {}); process.exit(6); }
if (probar) { console.log("PRUEBA OK (descarto)"); await get("/click", { sel: "ytve-endscreen-modal #discard-button >> visible=true" }).catch(() => {}); await d(2000); process.exit(0); }
console.log("guardar", await get("/click", { sel: "ytve-endscreen-modal #save-button >> visible=true" })); await d(8000);
// relectura
await get("/ir", { url: `https://studio.youtube.com/video/${id}/edit` }); await d(10000);
await get("/clicktexto", { texto: "End screen" }); await d(12000);
m = await modal();
const fin = (m.match(/Video: [^\n]*/g) || []);
console.log("relectura", JSON.stringify(fin));
await get("/click", { sel: "ytve-endscreen-modal #discard-button >> visible=true" }).catch(() => {});
process.exit(fin.some((l) => l.includes(frag)) ? 0 : 7);
