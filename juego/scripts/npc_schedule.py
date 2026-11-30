# 🧟 SupervivenciaGame
# Sistema de Horarios NPC Avanzado
# Build 0.5.1
# Versión v0.5.1


class HorarioNPC:


    def __init__(
        self,
        npc
    ):

        self.npc = npc


        # Estado actual

        self.actividad_actual = "Libre"



        # Lugares importantes

        self.trabajo = None

        self.casa = None



        # Horario diario

        self.horario = {


            6:
            "Despertar",


            7:
            "Prepararse",


            8:
            "Ir al trabajo",


            12:
            "Almorzar",


            13:
            "Continuar trabajo",


            18:
            "Volver a casa",


            20:
            "Tiempo libre",


            22:
            "Dormir"


        }





    # =================================
    # ASIGNAR TRABAJO
    # =================================


    def asignar_trabajo(
        self,
        trabajo
    ):

        self.trabajo = trabajo


        self.npc.trabajo = trabajo.nombre


        print(
            f"🏢 {self.npc.nombre} trabaja en {trabajo.nombre}"
        )





    # =================================
    # ASIGNAR CASA
    # =================================


    def asignar_casa(
        self,
        casa
    ):

        self.casa = casa


        self.npc.casa = casa


        print(
            f"🏠 {self.npc.nombre} vive en {casa}"
        )





    # =================================
    # ACTUALIZAR SEGÚN HORA
    # =================================


    def actualizar(
        self,
        hora
    ):


        if hora in self.horario:


            self.actividad_actual = (
                self.horario[hora]
            )


            print(
                f"🕒 {self.npc.nombre}: "
                f"{self.actividad_actual}"
            )



            self.ejecutar_accion(
                hora
            )





    # =================================
    # EJECUTAR VIDA
    # =================================


    def ejecutar_accion(
        self,
        hora
    ):


        if hora == 6:


            self.npc.energia -= 5


            print(
                "☀️ NPC despertando"
            )




        elif hora == 8:


            if self.trabajo:


                print(
                    f"🚶 {self.npc.nombre} va a trabajar"
                )


            else:

                print(
                    "🛠️ NPC busca actividad"
                )





        elif hora == 12:


            self.npc.hambre += 20


            if self.npc.hambre > 100:

                self.npc.hambre = 100



            print(
                "🍽️ NPC almorzó"
            )





        elif hora == 18:


            print(
                "🏠 NPC regresando a casa"
            )





        elif hora == 22:


            self.npc.energia = 100


            print(
                "😴 NPC durmiendo"
            )







    # =================================
    # ESTADO ACTUAL
    # =================================


    def mostrar_estado(
        self
    ):


        print("=" * 50)

        print(
            "📅 HORARIO NPC"
        )

        print("=" * 50)


        print(
            "NPC:",
            self.npc.nombre
        )


        print(
            "Actividad:",
            self.actividad_actual
        )


        print(
            "Trabajo:",
            self.trabajo
        )


        print(
            "Casa:",
            self.casa
        )


        print("=" * 50)