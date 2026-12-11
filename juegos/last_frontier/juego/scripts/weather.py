# ============================================================
# 🧟 SUPERVIVENCIA GAME
# 🌦️ Sistema Climático Dinámico
# Build 0.4.9.6
# ============================================================

import random


class Weather:

    def __init__(self):

        self.estado = "Despejado"

        self.temperatura = 20
        self.humedad = 50
        self.viento = 10
        self.nubosidad = 20

        self.visibilidad = "Buena"

        self.pronostico = "Buen tiempo"



    # ========================================================
    # ACTUALIZAR CLIMA
    # ========================================================

    def actualizar(self, tiempo=None):

        cambios = [

            "Despejado",
            "Parcialmente nublado",
            "Nublado",
            "Lluvia",
            "Tormenta"

        ]


        probabilidad = random.randint(1,100)


        if probabilidad <= 60:

            # mantiene clima

            pass


        elif probabilidad <= 80:

            self.estado = "Parcialmente nublado"


        elif probabilidad <= 90:

            self.estado = "Lluvia"


        else:

            self.estado = "Tormenta"



        # temperatura realista

        if self.estado == "Tormenta":

            self.temperatura -= random.randint(2,5)

            self.humedad = random.randint(75,95)

            self.viento = random.randint(30,70)

            self.nubosidad = random.randint(80,100)

            self.visibilidad = "Baja"

            self.pronostico = "Tormentas posibles"



        elif self.estado == "Lluvia":

            self.temperatura -= random.randint(1,3)

            self.humedad = random.randint(65,90)

            self.viento = random.randint(15,35)

            self.nubosidad = random.randint(60,90)

            self.visibilidad = "Reducida"

            self.pronostico = "Lluvia continua"



        elif self.estado == "Parcialmente nublado":

            self.temperatura += random.randint(-2,2)

            self.humedad = random.randint(40,70)

            self.viento = random.randint(5,25)

            self.nubosidad = random.randint(30,60)

            self.visibilidad = "Normal"

            self.pronostico = "Cambios posibles"



        else:

            self.temperatura += random.randint(-1,2)

            self.humedad = random.randint(35,65)

            self.viento = random.randint(3,15)

            self.nubosidad = random.randint(0,30)

            self.visibilidad = "Buena"

            self.pronostico = "Buen tiempo"



        # límites reales

        self.temperatura = max(
            -20,
            min(
                45,
                self.temperatura
            )
        )



    # ========================================================
    # MOSTRAR CLIMA
    # ========================================================

    def mostrar(self):

        print(
            f"☁️ Estado: {self.estado}"
        )

        print(
            f"🌡️ Temperatura: {self.temperatura}°C"
        )

        print(
            f"💧 Humedad: {self.humedad}%"
        )

        print(
            f"🌬️ Viento: {self.viento} km/h"
        )

        print(
            f"☁️ Nubosidad: {self.nubosidad}%"
        )

        print(
            f"👁️ Visibilidad: {self.visibilidad}"
        )

        print(
            f"📡 Pronóstico: {self.pronostico}"
        )