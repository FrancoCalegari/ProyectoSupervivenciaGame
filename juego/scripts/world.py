# ============================================================
# 🧟 SUPERVIVENCIA GAME
# 🌎 WORLD SYSTEM
# Build 0.4.9.6
# ============================================================


from scripts.location import Localizacion
from scripts.event import Evento
from scripts.weather import Weather
from scripts.time import Tiempo



class Mundo:


    def __init__(self):

        # zonas y estructuras

        self.zonas = []
        self.edificios = []


        # entidades

        self.zombies = []
        self.npcs = []

        self.jugador = None


        # eventos

        self.eventos = []


        # sistemas

        self.clima = Weather()

        self.tiempo = Tiempo()



    # ========================================================
    # CREAR MUNDO
    # ========================================================

    def iniciar_mundo(self):


        print()

        print("=" * 60)
        print("🌎 INICIANDO MUNDO")
        print("=" * 60)



        self.crear_edificios()

        self.crear_zonas()

        self.crear_conexiones()

        self.crear_eventos()



        print()

        print("🌦️ Sistema climático iniciado")

        print("⏰ Sistema de tiempo iniciado")

        print("✅ Mundo creado correctamente")



    # ========================================================
    # EDIFICIOS
    # ========================================================

    def crear_edificios(self):


        edificios = [

            "Casa abandonada",

            "Hospital",

            "Cabaña abandonada",

            "Fábrica",

            "Estación de servicio",

            "Búnker militar"

        ]



        for nombre in edificios:


            edificio = Localizacion(nombre)


            self.edificios.append(edificio)


            print(
                f"🏠 Edificio agregado: {nombre}"
            )



    # ========================================================
    # ZONAS
    # ========================================================

    def crear_zonas(self):


        datos = [

            (
                "Barrio Residencial",
                "Zona Urbana",
                "Medio"
            ),

            (
                "Hospital Abandonado",
                "Zona Médica",
                "Alto"
            ),

            (
                "Bosque",
                "Zona Natural",
                "Bajo"
            ),

            (
                "Zona Industrial",
                "Industrial",
                "Alto"
            ),

            (
                "Gasolinera",
                "Comercial",
                "Medio"
            ),

            (
                "Base Militar",
                "Militar",
                "Extremo"
            )

        ]



        for nombre,tipo,peligro in datos:


            zona = Localizacion(nombre)


            zona.tipo = tipo

            zona.peligro = peligro


            self.zonas.append(zona)



            print(
                f"🗺️ Zona agregada: {nombre}"
            )



    # ========================================================
    # CONEXIONES
    # ========================================================

    def crear_conexiones(self):


        conexiones = [

            (0,1),

            (0,2),

            (1,3),

            (2,4),

            (3,5),

            (4,5)

        ]



        for a,b in conexiones:


            print(
                f"🔗 {self.zonas[a].nombre} conectado con {self.zonas[b].nombre}"
            )



        print(
            "🔗 Conexiones del mundo creadas"
        )



    # ========================================================
    # EVENTOS
    # ========================================================

    def crear_eventos(self):


        evento = Evento(

            "Casa abandonada abierta",

            "Básico",

            1,

            5,

            1

        )


        self.eventos.append(evento)



        print(
            "📢 Evento agregado: Casa abandonada abierta"
        )



    # ========================================================
    # JUGADOR
    # ========================================================

    def colocar_jugador(self,jugador):


        self.jugador = jugador


        jugador.zona_actual = "Inicio"



        print(
            f"🧍 Jugador colocado: {jugador.nombre}"
        )



    # ========================================================
    # ZOMBIES
    # ========================================================

    def agregar_zombie(self,zombie):


        self.zombies.append(zombie)



        print(
            "🧟 Zombie agregado al mundo"
        )



    # ========================================================
    # ACTUALIZAR MUNDO
    # ========================================================

    def actualizar(self):


        print()

        print(
            "🌎 Actualizando mundo..."
        )


        # avanzar tiempo

        self.tiempo.actualizar()



        # actualizar clima

        self.clima.actualizar(
            self.tiempo
        )



        print(
            "✅ Mundo actualizado"
        )



    # ========================================================
    # ESTADO DEL MUNDO
    # ========================================================

    def mostrar_estado(self):


        print()

        print("="*50)



        self.tiempo.mostrar()



        print(
            f"🧟 Zombies: {len(self.zombies)}"
        )


        print(
            f"👥 NPC: {len(self.npcs)}"
        )



        print()

        print("="*50)

        print("🌦️ SISTEMA CLIMÁTICO")

        print("="*50)



        self.clima.mostrar()



        if self.eventos:


            print()

            print("📢 EVENTOS ACTIVOS")



            for evento in self.eventos:

                evento.mostrar()



        print()

        print("="*60)

        print("🗺️ MAPA: Mundo Postapocalíptico")

        print("="*60)



        for zona in self.zonas:


            print(
                f"❓ {zona.nombre} | {zona.tipo} | Peligro: {zona.peligro}"
            )



        print("="*60)