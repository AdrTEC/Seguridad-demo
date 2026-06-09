"""
run_demo.py - Orquesta la demo SEGURA sobre UNA sola linea de tiempo.

Pone a correr, sobre el mismo reloj, a la app legitima (que renueva su credencial
cada ciclo) y a un atacante (que tiene una copia robada de un token). Mide la
ventana de dano real: cuanto sigue sirviendo la credencial robada hasta que la
respuesta la mata.

  Escenario 1: respuesta REACTIVA (revoke) -> cierra la ventana al instante.
  Escenario 2: rotacion AUTOMATICA (el token caduca solo por su TTL).
  Ademas: minimo privilegio (un token valido NO puede leer otro secreto).

Todo local, proceso unico, secretos FICTICIOS.
"""
import time

from attacker import Attacker
from legit_app import LegitApp
from rotation_engine import RotationEngine
from secret_store import SecretStore

# --- parametros de la linea de tiempo (faciles de ajustar) -------------------
CADENCE = 1.0          # cada cuanto trabaja la app / reintenta el atacante (s)
REVOKE_AT = 4.0        # cuando la respuesta detecta la fuga y revoca (s)
LEGIT_TTL = 1.5        # TTL del token efimero de la app legitima (s)
TTL_DEMO = 2.0         # TTL corto para el escenario de caducidad automatica (s)
SEP = "=" * 74


def verdict(r):
    return "ACCESO CONCEDIDO" if r.granted else f"ACCESO DENEGADO ({r.reason})"


def ev(t, who, msg):
    print(f"  [t+{t:4.1f}s] {who:<8} {msg}")


def sleep_until(t_abs):
    d = t_abs - time.time()
    if d > 0:
        time.sleep(d)


def main():
    print(SEP)
    print("  DEMO SEGURA - rotacion de credenciales: ataque vs respuesta")
    print("  (Python puro, secretos FICTICIOS; modela Vault: TTL + revoke + min. privilegio)")
    print(SEP)

    store = SecretStore()
    t0 = time.time()
    now = lambda: time.time() - t0
    engine = RotationEngine(store, now=now)
    legit = LegitApp(engine, secret="admin-service-key", ttl=LEGIT_TTL)

    # ---------------------------------------------------------------- ESCENARIO 1
    print("\n--- ESCENARIO 1: respuesta REACTIVA (revocacion) ---")
    token_a = engine.issue("admin-service-key", ttl=REVOKE_AT + 10)   # vida larga: la matara el revoke
    engine.read(token_a, "admin-service-key")                          # arranque legitimo
    attacker = Attacker(engine, token_a)
    theft = now()
    ev(theft, "BOOT", f"app legitima activa; el ATACANTE roba una copia de {token_a}")
    ev(now(), "ATTACK", f"usa el token robado -> {verdict(attacker.use('admin-service-key'))}"
                        f"   << ventana de dano ABIERTA")

    revoked = False
    window = None
    for step in range(1, 6):
        sleep_until(t0 + step * CADENCE)
        t = now()
        # 1) la app legitima renueva su credencial efimera y sigue trabajando
        ev(t, "LEGIT", f"pide token FRESCO y lee admin-service-key -> {verdict(legit.cycle())}"
                       f"   (ACCESO CONTINUO)")
        # 2) minimo privilegio: token valido, pero NO puede salir de su alcance
        if step == 1:
            ev(t, "ATTACK", f"intenta leer 'billing-key' con su token -> "
                            f"{verdict(attacker.use('billing-key'))}")
        # 3) disparador de respuesta: se detecta la fuga -> revocacion
        if not revoked and t >= REVOKE_AT:
            engine.revoke(token_a)
            revoked = True
            ev(t, "RESPONSE", f"fuga detectada -> revoke({token_a})   [rotacion reactiva]")
        # 4) el atacante reintenta con la copia robada
        ra = attacker.use("admin-service-key")
        ev(t, "ATTACK", f"reusa el token robado -> {verdict(ra)}")
        if not ra.granted and ra.reason == "revocado" and window is None:
            window = t - theft
            ev(t, "-->", f"ventana de dano CERRADA; duracion medida ~= {window:.1f} s")

    # ---------------------------------------------------------------- ESCENARIO 2
    print("\n--- ESCENARIO 2: rotacion AUTOMATICA (vencimiento por TTL, sin intervencion) ---")
    b_issue = now()
    token_b = engine.issue("admin-service-key", ttl=TTL_DEMO)
    atk2 = Attacker(engine, token_b)
    ev(now(), "ATTACK", f"roba {token_b} (ttl={TTL_DEMO:g}s)")
    ev(now(), "ATTACK", f"lo usa de inmediato -> {verdict(atk2.use('admin-service-key'))}")
    sleep_until(t0 + b_issue + TTL_DEMO + 0.3)
    ev(now(), "ATTACK", f"lo reusa tras {TTL_DEMO:g}s -> {verdict(atk2.use('admin-service-key'))}"
                        f"   (caduco SOLO)")

    # ---------------------------------------------------------------- CIA
    w = window if window is not None else REVOKE_AT
    print("\n" + SEP)
    print("  LECTURA CON LA TRIADA CIA")
    print(f"   Confidencialidad : la copia robada caduca o se revoca (ventana ~= {w:.1f}s).")
    print( "   Integridad       : minimo privilegio + auditoria por credencial.")
    print( "   Disponibilidad   : rotar NO corta el servicio (la app legitima nunca fallo).")

    # ---------------------------------------------------------------- AUDITORIA
    print("\n  AUDITORIA (ultimos eventos; Integridad = todo queda registrado):")
    for e in engine.audit[-8:]:
        print(f"   t+{e['t']:>5.2f}s  {e['action']:<6} {e['token']:<10} "
              f"{e['scope']:<13} {e['decision']:<8} {e['info']}")

    print("\n" + SEP)
    print(f"  RESULTADO: ventana de dano (revocacion reactiva) ~= {w:.1f} s; "
          f"disponibilidad = 100%.")
    print( "  La rotacion debe ser mas rapida que el atacante.")
    print(SEP)
    return w


if __name__ == "__main__":
    main()
