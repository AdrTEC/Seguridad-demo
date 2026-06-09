"""
attacker.py - El atacante (Figura 1: "usa una copia robada de la credencial").

No vulnera nada: tiene una COPIA exacta de un token valido y la reusa tal cual,
una y otra vez. Su exito depende solo de si esa credencial sigue viva.
"""


class Attacker:
    def __init__(self, engine, stolen_token):
        self.engine = engine
        self.stolen = stolen_token       # copia robada de un token legitimo

    def use(self, secret="db-cred"):
        """Reusa la credencial robada para leer un secreto. Devuelve AccessResult."""
        return self.engine.read(self.stolen, secret)
