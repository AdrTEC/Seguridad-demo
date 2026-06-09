"""
legit_app.py - La aplicacion LEGITIMA (Figura 1: "renueva su credencial en cada ciclo").

Su unica regla de oro: NO guarda credenciales de larga vida. En cada ciclo de
trabajo pide un token FRESCO al motor y lo usa. Por eso una rotacion/revocacion
no la afecta: la proxima vuelta ya trae una credencial nueva (disponibilidad).
"""


class LegitApp:
    def __init__(self, engine, secret="db-cred", ttl=1.5):
        self.engine = engine
        self.secret = secret
        self.ttl = ttl

    def cycle(self):
        """Pide token efimero nuevo y lee su secreto. Devuelve AccessResult."""
        token = self.engine.issue(self.secret, ttl=self.ttl)
        return self.engine.read(token, self.secret)
