// scan.mjs — escáner mínimo de secretos (demo).  Ejecuta:  node scan.mjs
// Hace lo mismo que un bot: recorre archivos y busca patrones fijos con regex.
import { readFileSync } from "node:fs";

const FILES = ["public/config.js", "serviceAccountKey.json"];
const PATTERNS = {
  "Admin/Service key (svc_live_)": /svc_live_[A-Za-z0-9_]+/g,
  "Bloque de llave privada":       /-----BEGIN PRIVATE KEY-----/g,
  "Email de service account":      /[a-z0-9-]+@[a-z0-9-]+\.iam\.gserviceaccount\.com/g,
};

let total = 0;
console.log("escaneando el repositorio...\n");
for (const f of FILES) {
  let text;
  try { text = readFileSync(new URL(f, import.meta.url), "utf8"); }
  catch { continue; }
  for (const [label, rx] of Object.entries(PATTERNS)) {
    for (const m of text.matchAll(rx)) {
      total++;
      console.log(`  [HALLAZGO] ${label}  ->  ${String(m[0]).slice(0, 60)}   (${f})`);
    }
  }
}
console.log(
  `\n${total} secreto(s) expuesto(s). Una credencial filtrada ya es válida: ` +
  `el atacante no rompe nada, solo la usa. La respuesta está en la rama 'segura'.`
);
