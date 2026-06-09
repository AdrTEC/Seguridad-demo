# Rama `segura` — la respuesta (rotación con vault)

El mismo secreto que en la rama `insegura` se filtraba, aquí **ya no vive en el
código**: lo entrega un **vault** que emite credenciales **efímeras (TTL)**, permite
**revocarlas** al instante y aplica **mínimo privilegio**. Es la slide 10 del deck.

## Dos formas de verlo

**1) En la terminal (el motor real, en Python):**
```bash
python vault/run_demo.py      #  o:  .\run.ps1
```
Pone a correr, sobre la misma línea de tiempo, a un atacante con una copia robada y a
la app legítima. Robo → CONCEDIDO; al revocar → DENEGADO; ventana de daño ≈ 4 s; la
app legítima nunca se cae. También muestra la caducidad automática por TTL.

**2) En el navegador (visualización interactiva):**
Abre `public/index.html`, o despliégalo en Firebase Hosting igual que la insegura
(`firebase deploy`).

## Qué hay en `vault/`
- `rotation_engine.py` — emite / valida / revoca; aplica TTL, mínimo privilegio y auditoría.
- `secret_store.py` — almacén de secretos (FICTICIOS).
- `legit_app.py` — pide un token fresco en cada ciclo.
- `attacker.py` — reusa una copia robada.
- `run_demo.py` — orquesta la línea de tiempo y mide la ventana de daño.

## Alcance
Simulación didáctica de un vault tipo HashiCorp (TTL + revoke + mínimo privilegio +
auditoría). En producción se usarían motores de secretos dinámicos u OIDC. Secretos
**FICTICIOS**.
