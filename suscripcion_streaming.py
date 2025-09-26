# suscripcion_streaming.py
class SuscripcionStreaming:
    costos_suscripcion = {
        "Gratis": 0,
        "Estándar": 5.99,
        "Premium": 10.99
    }

    def __init__(self, usuario, tipo_suscripcion="Gratis"):
        self.usuario = usuario
        self.tipo_suscripcion = tipo_suscripcion
        self.costo_mensual = self.costos_suscripcion.get(tipo_suscripcion, 0)
        self.saldo_pendiente = self.costo_mensual  # Se cobra el primer mes de entrada

    def realizar_pago(self, monto):
        if monto <= 0:
            print(f"{self.usuario}: El monto ingresado no es válido.")
            return
        if monto >= self.saldo_pendiente:
            print(f"{self.usuario} pagó ${self.saldo_pendiente:.2f} y quedó sin deudas.")
            self.saldo_pendiente = 0
        else:
            self.saldo_pendiente -= monto
            print(f"{self.usuario} pagó ${monto:.2f}. Saldo restante: ${self.saldo_pendiente:.2f}")

    def cambiar_suscripcion(self, nuevo_tipo):
        if nuevo_tipo not in self.costos_suscripcion:
            print(f"{self.usuario}: Tipo de suscripción inválido.")
            return

        self.tipo_suscripcion = nuevo_tipo
        self.costo_mensual = self.costos_suscripcion[nuevo_tipo]
        self.saldo_pendiente += self.costo_mensual  # Se suma el nuevo cobro
        print(f"{self.usuario} cambió su suscripción a {nuevo_tipo}. Se agregó ${self.costo_mensual:.2f} al saldo.")

    def ver_contenido_exclusivo(self):
        if self.tipo_suscripcion == "Gratis":
            print(f"{self.usuario}: No tienes acceso a contenido exclusivo.")
        else:
            print(f"{self.usuario} está viendo contenido exclusivo.")

    def mostrar_info_suscripcion(self):
        print(f"Usuario: {self.usuario}")
        print(f"Tipo de suscripción: {self.tipo_suscripcion}")
        print(f"Costo mensual: ${self.costo_mensual:.2f}")
        print(f"Saldo pendiente: ${self.saldo_pendiente:.2f}")
        print("-" * 30)


# PRUEBAS

# Usuario 1: Comienza Gratis
usuario1 = SuscripcionStreaming("Laura", "Gratis")
usuario1.ver_contenido_exclusivo()
usuario1.cambiar_suscripcion("Estándar")
usuario1.realizar_pago(3)  # Pago parcial
usuario1.realizar_pago(3)  # Pago restante
usuario1.mostrar_info_suscripcion()

# Usuario 2: Comienza Estándar
usuario2 = SuscripcionStreaming("Carlos", "Estándar")
usuario2.ver_contenido_exclusivo()
usuario2.cambiar_suscripcion("Premium")
usuario2.realizar_pago(5)
usuario2.realizar_pago(10)
usuario2.mostrar_info_suscripcion()

# Usuario 3: Comienza Premium
usuario3 = SuscripcionStreaming("Ana", "Premium")
usuario3.realizar_pago(5)  # Pago menor al saldo
usuario3.ver_contenido_exclusivo()
usuario3.mostrar_info_suscripcion()
