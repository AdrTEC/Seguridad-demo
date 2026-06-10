# Rama `insegura` — el problema

Demo 100% local (sin servidor, sin dependencias). Muestra una credencial **estática**:
sin TTL, sin revocación. Si se roba, sirve **para siempre**.

## Cómo correrla

Abre `public/index.html` en el navegador. Nada más.

1. Haz clic en **"Robar credencial"**.
2. Haz clic en **"Atacante: usar copia robada"** — siempre `ACCESO CONCEDIDO`.
3. La ventana de daño es **∞**: la copia robada no caduca nunca.

## Qué demuestra

- Una credencial estática filtrada (en un commit, un log, un artefacto CI/CD)
  sigue siendo válida indefinidamente.
- No hace falta romper nada: la llave ya es válida, solo hay que usarla.

La respuesta está en la rama **`segura`** (rotación con TTL y revocación).

---
CE-1115 · Seguridad de la Información — credencial **generada en memoria**, fin educativo.
