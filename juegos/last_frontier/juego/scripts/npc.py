# 🧟 SupervivenciaGame
# Sistema Base de NPC
# Build 0.5.0
# Versión v0.5.0


class NPC:


    def __init__(
        self,
        nombre,
        edad=30,
        personalidad="Normal",
        trabajo="Sin trabajo"
    ):


        # =========================
        # IDENTIDAD
        # =========================

        self.nombre = nombre

        self.edad = edad

        self.personalidad = personalidad

        self.trabajo = trabajo



        # =========================
        # ESTADO
        # =========================

        self.vida = 100

        self.estado = "Vivo"



        # =========================
        # NECESIDADES
        # Estilo Sims + Project Zomboid
        # =========================

        self.hambre = 100

        self.energia = 100

        self.sed = 100

        self.estrés = 0



        # =========================
        # UBICACIÓN
        # =========================

        self.posicion = {

            "x": 0,

            "y": 0

        }


        self.casa = "Sin casa"

        self.zona_actual = "Inicio"



        # =========================
        # RELACIONES
        # =========================

        self.relaciones = {

        }



        # =========================
        # MEMORIA
        # =========================

        self.memoria = []



        # =========================
        # RUTINA DIARIA
        # =========================

        self.rutina = {


            "06:30": "Despertar",

            "07:00": "Desayunar",

            "08:00": "Ir al trabajo",

            "13:00": "Almorzar",

            "18:00": "Regresar a casa",

            "20:00": "Tiempo libre",

            "22:30": "Dormir"


        }




    # =================================
    # MOSTRAR INFORMACIÓN
    # =================================


    def mostrar_estado(
        self
    ):


        print("=" * 60)

        print(
            "🧍 ESTADO NPC"
        )

        print("=" * 60)


        print(
            f"Nombre: {self.nombre}"
        )


        print(
            f"Edad: {self.edad}"
        )


        print(
            f"Personalidad: {self.personalidad}"
        )


        print(
            f"Trabajo: {self.trabajo}"
        )


        print(
            f"Estado: {self.estado}"
        )


        print()

        print(
            "❤️ Vida:",
            self.vida
        )


        print(
            "🍖 Hambre:",
            self.hambre
        )


        print(
            "💧 Sed:",
            self.sed
        )


        print(
            "⚡ Energía:",
            self.energia
        )


        print(
            "😰 Estrés:",
            self.estrés
        )


        print()

        print(
            "📍 Zona:",
            self.zona_actual
        )


        print(
            "🏠 Casa:",
            self.casa
        )


        print("=" * 60)





    # =================================
    # CAMBIAR POSICIÓN
    # =================================


    def mover(
        self,
        x,
        y
    ):


        self.posicion["x"] = x

        self.posicion["y"] = y




    # =================================
    # CAMBIAR ZONA
    # =================================


    def cambiar_zona(
        self,
        zona
    ):


        self.zona_actual = zona


        print(
            f"📍 {self.nombre} está en {zona}"
        )






    # =================================
    # RUTINA SEGÚN HORA
    # =================================


    def actualizar_horario(
        self,
        hora
    ):


        hora_texto = f"{hora:02d}:00"


        acciones = {


            6: "Despertar",

            7: "Desayunar",

            8: "Trabajar",

            13: "Almorzar",

            18: "Volver a casa",

            20: "Descansar",

            22: "Dormir"


        }



        if hora in acciones:


            print(
                f"🕒 {self.nombre}: {acciones[hora]}"
            )


            return acciones[hora]



        return "Actividad libre"






    # =================================
    # NECESIDADES
    # =================================


    def actualizar_necesidades(
        self
    ):


        self.hambre -= 2

        self.sed -= 2

        self.energia -= 1



        if self.hambre < 0:

            self.hambre = 0



        if self.sed < 0:

            self.sed = 0



        if self.energia < 0:

            self.energia = 0






    # =================================
    # RELACIÓN CON JUGADOR
    # =================================


    def modificar_relacion(
        self,
        personaje,
        cantidad
    ):


        if personaje not in self.relaciones:


            self.relaciones[personaje] = 0



        self.relaciones[personaje] += cantidad



        if self.relaciones[personaje] > 100:

            self.relaciones[personaje] = 100



        if self.relaciones[personaje] < -100:

            self.relaciones[personaje] = -100



        print(
            f"🤝 Relación con {personaje}:",
            self.relaciones[personaje]
        )






    # =================================
    # MEMORIA
    # =================================


    def recordar(
        self,
        evento
    ):


        self.memoria.append(
            evento
        )


        print(
            f"🧠 {self.nombre} recuerda:"
            f" {evento}"
        )







    # =================================
    # RECIBIR DAÑO
    # =================================


    def recibir_daño(
        self,
        cantidad
    ):


        self.vida -= cantidad



        print(
            f"💥 {self.nombre} recibió {cantidad} daño"
        )



        if self.vida <= 0:


            self.morir()






    # =================================
    # MUERTE
    # =================================


    def morir(
        self
    ):


        self.vida = 0

        self.estado = "Muerto"



        print(
            f"☠️ {self.nombre} murió"
        )







    # =================================
    # INTERACCIÓN
    # =================================


    def hablar(
        self,
        jugador
    ):


        print(
            f"💬 {self.nombre} habla con {jugador}"
        )


        self.recordar(
            f"Habló con {jugador}"
        )





    # =================================
    # EVENTO
    # =================================


    def evento(
        self,
        descripcion
    ):


        print(
            f"📢 Evento para {self.nombre}: {descripcion}"
        )


        self.recordar(
            descripcion
        )