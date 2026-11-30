# 🧟 SupervivenciaGame
# Sistema de Vehículos Mejorado
# BUILD SISTEMA VEHICULAR
# Versión: v0.3.0


class Vehiculo:


    def __init__(
        self,
        nombre,
        tipo,
        combustible_max=100,
        velocidad_max=120
    ):


        # Información básica

        self.nombre = nombre

        self.tipo = tipo


        # Ej:
        # Auto
        # Camioneta
        # Moto
        # Camión



        # Movimiento

        self.velocidad = 0

        self.velocidad_max = velocidad_max



        # Combustible

        self.combustible = combustible_max

        self.combustible_max = combustible_max



        # Estado

        self.motor_encendido = False

        self.estado = "Bueno"

        self.durabilidad = 100



        # Jugador

        self.conductor = None



        # Posición

        self.posicion = {

            "x": 0,

            "y": 0

        }



        # Interacciones


        self.puerta_abierta = False

        self.ventana_abierta = False

        self.baul_abierto = False



        # Luces


        self.luces = False

        self.luces_altas = False

        self.balizas = False



        # Radio


        self.radio_encendida = False

        self.estacion_radio = "Apagada"



        # Inventario vehículo


        self.inventario = []





    # =========================
    # Entrar vehículo
    # =========================


    def entrar(
        self,
        jugador
    ):


        if self.conductor:


            print(
                "❌ El vehículo ya tiene conductor"
            )

            return



        self.conductor = jugador



        print(
            f"🚗 {jugador.nombre} entró al {self.nombre}"
        )





    # =========================
    # Salir vehículo
    # =========================


    def salir(
        self
    ):


        if self.conductor is None:


            print(
                "❌ No hay conductor"
            )

            return



        print(
            f"🚶 {self.conductor.nombre} salió del vehículo"
        )


        self.conductor = None





    # =========================
    # Motor
    # =========================


    def encender_motor(
        self
    ):


        if self.combustible <= 0:


            print(
                "❌ Sin combustible"
            )

            return



        self.motor_encendido = True



        print(
            "🔑 Motor encendido"
        )





    def apagar_motor(
        self
    ):


        self.motor_encendido = False



        self.velocidad = 0



        print(
            "🛑 Motor apagado"
        )







    # =========================
    # Conducir
    # =========================


    def conducir(
        self,
        velocidad
    ):


        if not self.motor_encendido:


            print(
                "❌ Motor apagado"
            )

            return



        if self.conductor is None:


            print(
                "❌ No hay conductor"
            )

            return



        if velocidad > self.velocidad_max:


            velocidad = self.velocidad_max



        self.velocidad = velocidad



        consumo = velocidad * 0.01



        self.combustible -= consumo



        if self.combustible < 0:

            self.combustible = 0



        print(
            f"🚗 Velocidad: {velocidad} km/h"
        )





    # =========================
    # Frenar
    # =========================


    def frenar(
        self
    ):


        self.velocidad = 0



        print(
            "🛑 Vehículo detenido"
        )





    # =========================
    # Luces
    # =========================


    def cambiar_luces(
        self
    ):


        self.luces = not self.luces



        estado = "encendidas" if self.luces else "apagadas"



        print(
            f"💡 Luces {estado}"
        )





    def luces_altas_modo(
        self
    ):


        self.luces_altas = not self.luces_altas



        print(
            "🔦 Luces altas activadas"
            if self.luces_altas
            else
            "💡 Luces altas apagadas"
        )





    # =========================
    # Balizas
    # =========================


    def activar_balizas(
        self
    ):


        self.balizas = not self.balizas



        print(
            "🚨 Balizas activadas"
            if self.balizas
            else
            "🚨 Balizas apagadas"
        )





    # =========================
    # Radio
    # =========================


    def encender_radio(
        self,
        estacion="Radio Supervivencia"
    ):


        self.radio_encendida = True

        self.estacion_radio = estacion



        print(
            f"📻 Radio: {estacion}"
        )





    def apagar_radio(
        self
    ):


        self.radio_encendida = False

        self.estacion_radio = "Apagada"



        print(
            "📻 Radio apagada"
        )





    # =========================
    # Puertas ventanas baúl
    # =========================


    def abrir_puerta(
        self
    ):


        self.puerta_abierta = True



        print(
            "🚪 Puerta abierta"
        )





    def cerrar_puerta(
        self
    ):


        self.puerta_abierta = False



        print(
            "🚪 Puerta cerrada"
        )





    def abrir_ventana(
        self
    ):


        self.ventana_abierta = True



        print(
            "🪟 Ventana abierta"
        )





    def cerrar_ventana(
        self
    ):


        self.ventana_abierta = False



        print(
            "🪟 Ventana cerrada"
        )





    def abrir_baul(
        self
    ):


        self.baul_abierto = True



        print(
            "📦 Baúl abierto"
        )





    # =========================
    # Daño
    # =========================


    def recibir_danio(
        self,
        cantidad
    ):


        self.durabilidad -= cantidad



        print(
            f"💥 Vehículo recibió {cantidad} daño"
        )



        if self.durabilidad <= 0:


            self.durabilidad = 0

            self.estado = "Destruido"



            print(
                "💀 Vehículo destruido"
            )





    # =========================
    # Reparación
    # =========================


    def reparar(
        self,
        cantidad=100
    ):


        self.durabilidad += cantidad



        if self.durabilidad > 100:


            self.durabilidad = 100



        self.estado = "Bueno"



        print(
            "🔧 Vehículo reparado"
        )





    # =========================
    # Empujar vehículo
    # =========================


    def empujar(
        self,
        fuerza
    ):


        if self.motor_encendido:


            print(
                "❌ No puedes empujar un vehículo encendido"
            )

            return



        self.posicion["x"] += fuerza



        print(
            f"💪 Vehículo movido manualmente fuerza: {fuerza}"
        )





    # =========================
    # Estado
    # =========================


    def mostrar_estado(
        self
    ):


        print("=" * 50)

        print(
            f"🚗 Vehículo: {self.nombre}"
        )


        print(
            f"Tipo: {self.tipo}"
        )


        print(
            f"Motor: {'Encendido' if self.motor_encendido else 'Apagado'}"
        )


        print(
            f"Combustible: {round(self.combustible,2)}/{self.combustible_max}"
        )


        print(
            f"Durabilidad: {self.durabilidad}%"
        )


        print(
            f"Estado: {self.estado}"
        )


        print(
            f"Radio: {self.estacion_radio}"
        )


        print("=" * 50)





    # =========================
    # Guardado
    # =========================


    def to_dict(
        self
    ):


        return {


            "nombre": self.nombre,

            "tipo": self.tipo,

            "combustible": self.combustible,

            "durabilidad": self.durabilidad,

            "estado": self.estado,

            "posicion": self.posicion,

            "radio": self.estacion_radio

        }