# 🧟 SupervivenciaGame
# Sistema de eventos dinámicos
# Build 0.4.9.5.3


class Evento:


    def __init__(
        self,
        nombre,
        nivel,
        prioridad=1,
        peligro=0,
        duracion=1,
        efectos=None
    ):


        self.nombre = nombre

        self.nivel = nivel

        self.prioridad = prioridad

        self.peligro = peligro

        self.duracion = duracion

        self.duracion_restante = duracion

        self.efectos = efectos if efectos else []

        self.zona = "Mundo"

        self.activo = True






    # ======================================
    # ACTUALIZAR EVENTO
    # ======================================


    def actualizar(self):


        if self.duracion_restante > 0:

            self.duracion_restante -= 1



        if self.duracion_restante <= 0:

            self.activo = False






    # ======================================
    # MOSTRAR EVENTO
    # ======================================


    def mostrar(self):


        print()

        print("=" * 50)

        print("📢 EVENTO ACTIVO")

        print("=" * 50)


        print(
            f"🌎 Nombre: {self.nombre}"
        )


        print(
            f"⚠️ Nivel: {self.nivel}"
        )


        print(
            f"⭐ Prioridad: {self.prioridad}"
        )


        print(
            f"☠️ Peligro generado: {self.peligro}%"
        )


        print(
            f"⏳ Duración restante: {self.duracion_restante} días"
        )


        print()

        print(
            "🗺️ Zona afectada:"
        )


        print(
            f"- {self.zona}"
        )



        print()

        print(
            "🔥 Consecuencias:"
        )


        for efecto in self.efectos:

            print(
                f"- {efecto}"
            )


        print("=" * 50)






    # ======================================
    # FINALIZAR EVENTO
    # ======================================


    def finalizar(self):


        self.activo = False


        self.duracion_restante = 0