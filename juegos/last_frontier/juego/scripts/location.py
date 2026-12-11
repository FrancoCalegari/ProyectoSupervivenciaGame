# 🧟 SupervivenciaGame
# Sistema de localizaciones del mundo
# Build 0.4.9.5.1


class Localizacion:


    def __init__(
        self,
        nombre,
        tipo="Desconocido",
        peligro="Bajo"
    ):


        self.nombre = nombre

        self.tipo = tipo

        self.peligro = peligro


        self.recursos = []

        self.edificios = []

        self.eventos = []


        self.explorada = False


        self.conectada = []






    # =====================================
    # RECURSOS
    # =====================================


    def agregar_recurso(
        self,
        recurso
    ):


        self.recursos.append(
            recurso
        )







    # =====================================
    # EDIFICIOS
    # =====================================


    def agregar_edificio(
        self,
        edificio
    ):


        self.edificios.append(
            edificio
        )







    # =====================================
    # EVENTOS
    # =====================================


    def agregar_evento(
        self,
        evento
    ):


        self.eventos.append(
            evento
        )








    # =====================================
    # CONEXIONES
    # =====================================


    def conectar(
        self,
        zona
    ):


        if zona not in self.conectada:

            self.conectada.append(
                zona
            )







    # =====================================
    # EXPLORAR
    # =====================================


    def explorar(self):


        self.explorada = True


        return (

            f"Zona explorada: {self.nombre}"

        )








    # =====================================
    # INFORMACIÓN
    # =====================================


    def mostrar(self):


        print()

        print("=" * 50)

        print(
            f"🗺️ Zona: {self.nombre}"
        )


        print(
            f"🏷️ Tipo: {self.tipo}"
        )


        print(
            f"⚠️ Peligro: {self.peligro}"
        )


        print(
            f"🔍 Explorada: {self.explorada}"
        )


        print(
            f"🌲 Recursos: {len(self.recursos)}"
        )


        print(
            f"🏠 Edificios: {len(self.edificios)}"
        )


        print(
            f"📢 Eventos: {len(self.eventos)}"
        )


        print("=" * 50)