# ============================================================
# 🧟 SUPERVIVENCIA GAME
# ⏰ Sistema de Tiempo Dinámico
# Build 0.4.9.6
# ============================================================


class Tiempo:


    def __init__(self):

        self.dia = 1
        self.mes = 1
        self.ano = 1

        self.hora = 8
        self.minuto = 0

        self.estacion = "Primavera"



    # ========================================================
    # ACTUALIZAR TIEMPO
    # ========================================================

    def actualizar(self):

        # avance del mundo
        self.minuto += 30


        if self.minuto >= 60:

            self.minuto = 0

            self.hora += 1



        if self.hora >= 24:

            self.hora = 0

            self.dia += 1



        # cambio de mes

        if self.dia > 30:

            self.dia = 1

            self.mes += 1



        if self.mes > 12:

            self.mes = 1

            self.ano += 1



        self.actualizar_estacion()



    # ========================================================
    # ESTACIONES
    # ========================================================

    def actualizar_estacion(self):


        if self.mes in [12,1,2]:

            self.estacion = "Verano"


        elif self.mes in [3,4,5]:

            self.estacion = "Otoño"


        elif self.mes in [6,7,8]:

            self.estacion = "Invierno"


        else:

            self.estacion = "Primavera"



    # ========================================================
    # MOMENTO DEL DIA
    # ========================================================

    def momento_dia(self):


        if 6 <= self.hora < 12:

            return "Mañana"


        elif 12 <= self.hora < 18:

            return "Tarde"


        elif 18 <= self.hora < 22:

            return "Atardecer"


        else:

            return "Noche"



    # ========================================================
    # MOSTRAR TIEMPO
    # ========================================================

    def mostrar(self):


        print("\n==================================================")
        print("⏰ TIEMPO DEL MUNDO")
        print("==================================================")


        print(
            f"📅 Día: {self.dia}/{self.mes}/{self.ano}"
        )


        print(
            f"🕒 Hora: {self.hora:02d}:{self.minuto:02d}"
        )


        print(
            f"🌎 Momento: {self.momento_dia()}"
        )


        print(
            f"🍂 Estación: {self.estacion}"
        )


        print(
            "=================================================="
        )