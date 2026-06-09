"""
rotation_engine.py - "Motor de emision y rotacion" (Figura 1 del informe).

Modela en Python las tres propiedades que importan de un sistema tipo Vault:
  - TTL            : cada credencial nace con tiempo de vida y caduca sola.
  - revocacion     : una credencial comprometida se invalida al instante.
  - minimo privilegio + auditoria : cada token lee SOLO su secreto, y todo
                     intento queda registrado.

Alcance (igual que aclara el informe): es una SIMULACION didactica. En
produccion se usarian motores de secretos dinamicos / OIDC, no estos tokens.
"""
import secrets as _secrets
import time
from collections import namedtuple

# Resultado de un intento de lectura.
AccessResult = namedtuple("AccessResult", "granted reason value token")


class _Token:
    __slots__ = ("id", "scope", "issued_at", "expires_at", "revoked")

    def __init__(self, tid, scope, issued_at, ttl):
        self.id = tid
        self.scope = scope            # un solo secreto: minimo privilegio
        self.issued_at = issued_at
        self.expires_at = issued_at + ttl
        self.revoked = False


class RotationEngine:
    def __init__(self, store, now=time.time):
        self.store = store
        self._now = now               # reloj inyectable (relativo en la demo)
        self._tokens = {}
        self.audit = []               # bitacora: cada decision queda registrada

    # --- emision -------------------------------------------------------------
    def issue(self, scope, ttl):
        tid = "tok_" + _secrets.token_hex(3)
        self._tokens[tid] = _Token(tid, scope, self._now(), ttl)
        self._log("ISSUE", tid, scope, "ok", f"ttl={ttl:g}s")
        return tid

    # --- revocacion (rotacion REACTIVA) -------------------------------------
    def revoke(self, tid):
        t = self._tokens.get(tid)
        if t:
            t.revoked = True
        self._log("REVOKE", tid, t.scope if t else "?", "ok", "credencial invalidada")

    # --- lectura con control de acceso --------------------------------------
    def read(self, tid, secret_name):
        now = self._now()
        t = self._tokens.get(tid)
        if t is None:
            return self._deny(tid, secret_name, "token-desconocido")
        if t.revoked:
            return self._deny(tid, secret_name, "revocado")
        if now >= t.expires_at:                       # rotacion AUTOMATICA por TTL
            return self._deny(tid, secret_name, "expirado-por-TTL")
        if secret_name != t.scope:                    # minimo privilegio
            return self._deny(tid, secret_name, "fuera-de-alcance (minimo privilegio)")
        value = self.store.get(secret_name)
        self._log("READ", tid, secret_name, "GRANTED", "")
        return AccessResult(True, "ok", value, tid)

    # --- helpers -------------------------------------------------------------
    def _deny(self, tid, secret_name, reason):
        self._log("READ", tid, secret_name, "DENIED", reason)
        return AccessResult(False, reason, None, tid)

    def _log(self, action, tid, scope, decision, extra):
        self.audit.append({
            "t": round(self._now(), 2),
            "action": action,
            "token": tid,
            "scope": scope,
            "decision": decision,
            "info": extra,
        })
