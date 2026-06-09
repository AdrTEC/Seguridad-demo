"""
secret_store.py - "Almacen de secretos" (el recuadro Vault de la Figura 1).

Guarda los secretos FICTICIOS. No decide quien accede: de eso se encarga el
motor de rotacion (rotation_engine.py), que aplica TTL, minimo privilegio y
auditoria. Aqui solo se guardan y se leen por nombre.
"""

# Secretos FICTICIOS. Ninguno es real ni apunta a un servicio real.
# 'admin-service-key' es justo el que se filtraba en la rama 'insegura':
# aqui ya no vive en el codigo, lo entrega el vault con TTL y revocacion.
SECRETS = {
    "admin-service-key": "svc_live_FAKE_admin_2f9b1c0e_DEMO_no_es_real_0000",  # FICTICIO
    "billing-key":       "sk_live_FAKE_billing_0000",                          # FICTICIO
}


class SecretStore:
    def __init__(self, data=None):
        self._data = dict(data if data is not None else SECRETS)

    def get(self, name):
        return self._data[name]          # KeyError si el secreto no existe

    def names(self):
        return list(self._data)
