# Seguridad-demo — Secretos en repos y pipelines CI/CD

Material de demostración para **CE-1115 · Seguridad de la Información**. Acompaña al
informe sobre **fuga de secretos** y su **respuesta: rotación de credenciales**.

> ⚠️ Todo usa **secretos FICTICIOS**. No hay credenciales reales en este repo.

## Ramas

- **`insegura`** — *el problema*. Una web app con un secreto **hardcodeado y
  commiteado** al repo público (la fuga). Se despliega en **Firebase Hosting**.
- **`segura`** — *la respuesta*. El secreto ya no vive en el código: se sirve desde
  un **vault** con credenciales **efímeras (TTL) + revocación + mínimo privilegio**.

```bash
git checkout insegura   # la fuga  (deploy a Firebase Hosting)
git checkout segura     # la rotación (vault en Python)
```

## La idea de fondo

Un secreto filtrado **ya es una llave válida**: quien la encuentra no rompe nada,
solo la usa. Por eso detectar no basta; hay que **responder**: rotar más rápido que
el atacante. Las dos ramas muestran ese contraste, de punta a punta.
