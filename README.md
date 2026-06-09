# Rama `insegura` — la fuga

Web app de demostración **desplegada en Firebase Hosting** cuyo repositorio público
contiene un secreto **hardcodeado** (ficticio). Es el "antes": el problema.

## Qué hay
- `public/` — la web app (HTML/CSS/JS estático).
- `public/config.js` — ⚠ el secreto **hardcodeado** (FICTICIO) que viaja al repo.
- `serviceAccountKey.json` — ⚠ un *service account* **FICTICIO** commiteado en la raíz.
- `scan.mjs` — un "escáner" mínimo que encuentra los secretos con un regex.
- `firebase.json` / `.firebaserc` — configuración de Firebase Hosting.

## Verlo localmente
```bash
node scan.mjs          # como un bot: encuentra los secretos en segundos
```
Abre `public/index.html` en el navegador para ver la página.

## Desplegar (requiere tu cuenta)
```bash
npm install -g firebase-tools
firebase login
firebase deploy        # publica public/ en Firebase Hosting
```

## Ética / alcance
Todos los secretos son **FICTICIOS**. La `apiKey` web de Firebase **no** se usa aquí
(es pública por diseño y no concede acceso); el proyecto solo se referencia para
*hosting*. La respuesta a esta fuga está en la rama **`segura`** (rotación con vault).
