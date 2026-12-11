# 🧟 SupervivenciaGame
# Sistema Tiempo Vivo Avanzado
# Build 0.4.3
# Versión v0.4.3


class CicloDia:


    def __init__(self):


        # =========================
        # CALENDARIO
        # =========================

        self.año = 1

        self.mes = 1

        self.semana = 1

        self.dia = 1



        self.meses = [

            "Enero",
            "Febrero",
            "Marzo",
            "Abril",
            "Mayo",
            "Junio",
            "Julio",
            "Agosto",
            "Septiembre",
            "Octubre",
            "Noviembre",
            "Diciembre"

        ]



        # =========================
        # TIEMPO
        # =========================

        self.hora = 6

        self.minutos = 0



        # =========================
        # ESTADO DEL DIA
        # =========================

        self.estado = "Mañana"



        # =========================
        # ESTACIONES
        # =========================

        self.estacion = "Invierno"



        # =========================
        # CLIMA
        # =========================

        self.clima = "Despejado"



        # =========================
        # VELOCIDAD
        # =========================

        self.velocidad = "Normal"

        self.multiplicador_tiempo = 1




    # =================================
    # AVANZAR TIEMPO
    # =================================


    def avanzar_tiempo(
        self,
        minutos=10
    ):


        self.minutos += (
            minutos *
            self.multiplicador_tiempo
        )



        while self.minutos >= 60:


            self.minutos -= 60

            self.hora += 1



        while self.hora >= 24:


            self.hora -= 24

            self.nuevo_dia()



        self.actualizar_estado()

        self.actualizar_estacion()

        self.actualizar_clima()





    # =================================
    # NUEVO DIA
    # =================================


    def nuevo_dia(
        self
    ):


        self.dia += 1



        if self.dia % 7 == 0:


            self.semana += 1




        # 30 días por mes

        if self.dia > 30:


            self.dia = 1

            self.mes += 1




        if self.mes > 12:


            self.mes = 1

            self.año += 1

            self.semana = 1




        print(
            "🌅 Nuevo día creado"
        )






    # =================================
    # MOMENTO DEL DIA
    # =================================


    def actualizar_estado(
        self
    ):


        if 6 <= self.hora < 12:


            self.estado = "Mañana"



        elif 12 <= self.hora < 18:


            self.estado = "Día"



        elif 18 <= self.hora < 21:


            self.estado = "Atardecer"



        else:


            self.estado = "Noche"







    # =================================
    # ESTACIONES
    # =================================


    def actualizar_estacion(
        self
    ):


        if self.mes in [3,4,5]:


            self.estacion = "Primavera"



        elif self.mes in [6,7,8]:


            self.estacion = "Verano"



        elif self.mes in [9,10,11]:


            self.estacion = "Otoño"



        else:


            self.estacion = "Invierno"







    # =================================
    # CLIMA DINAMICO
    # =================================


    def actualizar_clima(
        self
    ):


        if self.estacion == "Invierno":


            self.clima = "Frío"



        elif self.estacion == "Verano":


            self.clima = "Caluroso"



        elif self.estacion == "Otoño":


            self.clima = "Viento y lluvia"



        elif self.estacion == "Primavera":


            self.clima = "Templado"






    # =================================
    # CONFIGURAR VELOCIDAD
    # =================================


    def cambiar_velocidad(
        self,
        velocidad
    ):


        self.velocidad = velocidad



        if velocidad == "Realista":


            self.multiplicador_tiempo = 1



        elif velocidad == "Normal":


            self.multiplicador_tiempo = 5



        elif velocidad == "Rapida":


            self.multiplicador_tiempo = 15



        elif velocidad == "Muy rapida":


            self.multiplicador_tiempo = 60



        print(
            f"⏱️ Velocidad: {velocidad}"
        )






    # =================================
    # OBTENER FECHA
    # =================================


    def obtener_fecha(
        self
    ):


        return (

            f"Día {self.dia} "
            f"de {self.meses[self.mes-1]} "
            f"Año {self.año}"

        )






    # =================================
    # OBTENER HORA
    # =================================


    def obtener_hora(
        self
    ):


        return (

            f"{self.hora:02d}:"
            f"{self.minutos:02d}"

        )






    # =================================
    # EVENTOS DEL HORARIO
    # =================================


    def evento_actual(
        self
    ):


        if self.hora == 8:


            return "🏪 Los negocios abren"



        elif self.hora == 18:


            return "🏠 NPC regresan a sus hogares"



        elif self.hora >= 22:


            return "🧟 Aumenta actividad zombie"



        else:


            return "🌎 Mundo funcionando"







    # =================================
    # MOSTRAR ESTADO
    # =================================


    def mostrar(
        self
    ):


        print("=" * 60)

        print(
            "🌎 SISTEMA DE TIEMPO VIVO"
        )

        print("=" * 60)


        print(
            f"📅 {self.obtener_fecha()}"
        )


        print(
            f"🕒 Hora: {self.obtener_hora()}"
        )


        print(
            f"🌅 Momento: {self.estado}"
        )


        print(
            f"🍂 Estación: {self.estacion}"
        )


        print(
            f"🌦️ Clima: {self.clima}"
        )


        print(
            f"⚙️ Velocidad: {self.velocidad}"
        )


        print(
            f"📌 Evento: {self.evento_actual()}"
        )


        print("=" * 60)