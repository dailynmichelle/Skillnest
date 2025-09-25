# suscripcion_streaming.py

class SuscripcionStreaming:
    costos_suscripcion = {"Gratis": 0, "Estándar": 5.99, "Premium": 10.99}

    def __init__(self, usuario, tipo_suscripcion="Gratis"):
        self.usuario = usuario
        if tipo_suscripcion not in self.costos_suscripcion:
            raise ValueError(f"Tipo de suscripción inválido: {tipo_suscripcion}")
        self.tipo_suscripcion = tipo_suscripcion
        self.costo_mensual = self.costos_suscripcion[tipo_suscripcion]
        self.saldo_pendiente = self.costo_mensual  # Se cobra el primer mes al crear

    def realizar_pago(self, monto):
        if monto <= 0:
            print(f"[{self.usuario}] El monto debe ser mayor que 0.")
            return
        if monto >= self.saldo_pendiente:
            print(f"[{self.usuario}] Pago de ${monto:.2f} realizado. Saldo saldado.")
            self.saldo_pendiente = 0
        else:
            self.saldo_pendiente -= monto
            print(f"[{self.usuario}] Pago parcial de ${monto:.2f}. Saldo restante: ${self.saldo_pendiente:.2f}")

    def cambiar_suscripcion(self, nuevo_tipo):
        if nuevo_tipo not in self.costos_suscripcion:
            print(f"[{self.usuario}] Tipo de suscripción inválido.")
            return
        self.tipo_suscripcion = nuevo_tipo
        self.costo_mensual = self.costos_suscripcion[nuevo_tipo]
        self.saldo_pendiente += self.costo_mensual  # Se cobra el nuevo mes
        print(f"[{self.usuario}] Suscripción cambiada a {nuevo_tipo}. Nuevo saldo: ${self.saldo_pendiente:.2f}")

    def ver_contenido_exclusivo(self):
        if self.tipo_suscripcion == "Gratis":
            print(f"[{self.usuario}] Acceso denegado: suscripción gratuita.")
        else:
            print(f"[{self.usuario}] Accediendo a contenido exclusivo con suscripción {self.tipo_suscripcion}.")

    def mostrar_info_suscripcion(self):
        print(f"--- Información de suscripción de {self.usuario} ---")
        print(f"Tipo de suscripción: {self.tipo_suscripcion}")
        print(f"Costo mensual: ${self.costo_mensual:.2f}")
        print(f"Saldo pendiente: ${self.saldo_pendiente:.2f}")
        print("---------------------------------------------\n")


# PRUEBAS / SIMULACIÓN DE USO
# Crear usuarios
usuario1 = SuscripcionStreaming("Carlos", "Gratis")
usuario2 = SuscripcionStreaming("Lucía", "Estándar")
usuario3 = SuscripcionStreaming("Mateo", "Premium")

# Usuario 1: ver contenido, mejorar suscripción, pagar
usuario1.ver_contenido_exclusivo()
usuario1.cambiar_suscripcion("Estándar")
usuario1.realizar_pago(5.99)
usuario1.mostrar_info_suscripcion()

# Usuario 2: ver contenido, cambiar a Premium, pagar dos veces
usuario2.ver_contenido_exclusivo()
usuario2.cambiar_suscripcion("Premium")
usuario2.realizar_pago(5.99)
usuario2.realizar_pago(10.99)
usuario2.mostrar_info_suscripcion()

# Usuario 3: pagar monto menor, ver contenido
usuario3.realizar_pago(5.00)  # pago parcial
usuario3.ver_contenido_exclusivo()
usuario3.mostrar_info_suscripcion()
