# 🧟 SupervivenciaGame
# Núcleo principal del juego
# Build 0.4.9.5


import time


from scripts.world import Mundo
from scripts.player import Jugador
from scripts.zombie import Zombie





VERSION = "Build 0.4.9.5"





class SupervivenciaGame:


    def __init__(self):

        self.nombre = "SupervivenciaGame"

        self.version = VERSION

        self.estado = "Preparando"


        self.mundo = None

        self.jugador = None


        self.corriendo = True







    # =====================================
    # INICIO
    # =====================================


    def iniciar(self):

        print("=" * 60)
        print("🧟 SUPERVIVIENCIIAGAME")
        print("=" * 60)


        print(
            f"🎮 Juego: {self.nombre}"
        )


        print(
            f"📌 Versión: {self.version}"
        )


        print(
            f"⚙️ Estado: {self.estado}"
        )


        self.menu_principal()







    # =====================================
    # MENU PRINCIPAL
    # =====================================


    def menu_principal(self):


        while True:


            print()

            print("=" * 60)
            print("🎮 MENÚ PRINCIPAL")
            print("=" * 60)

            print("1. Nueva partida")
            print("2. Salir")


            opcion = input(
                "Seleccionar opción: "
            )



            if opcion == "1":

                self.nueva_partida()

                break



            elif opcion == "2":

                self.cerrar()

                break



            else:

                print(
                    "❌ Opción incorrecta"
                )









    # =====================================
    # NUEVA PARTIDA
    # =====================================


    def nueva_partida(self):


        print()

        print(
            "🌎 Creando mundo..."
        )


        self.estado = "Activo"





        # Crear mundo


        self.mundo = Mundo()



        self.mundo.iniciar_mundo()





        # Crear jugador


        self.jugador = Jugador(
            "Superviviente"
        )



        self.mundo.colocar_jugador(
            self.jugador
        )






        # Crear zombies iniciales


        for i in range(3):


            nuevo_zombie = Zombie()



            self.mundo.agregar_zombie(
                nuevo_zombie
            )





        print()

        print(
            "🚀 SupervivenciaGame iniciado correctamente"
        )



        self.loop_juego()










    # =====================================
    # BUCLE PRINCIPAL
    # =====================================


    def loop_juego(self):


        ciclo = 0



        while self.corriendo:


            ciclo += 1



            print()

            print(
                "🔄 Actualizando mundo:",
                ciclo
            )




            try:

                self.mundo.actualizar()


            except Exception as error:

                print(
                    "⚠️ Error actualización mundo:",
                    error
                )





            try:

                self.mundo.mostrar_estado()


            except Exception as error:

                print(
                    "⚠️ Error mostrando estado:",
                    error
                )





            print()

            print("1. Continuar")

            print("2. Guardar y salir")



            opcion = input(
                "Acción: "
            )



            if opcion == "2":

                self.cerrar()



            else:

                time.sleep(1)









    # =====================================
    # CIERRE
    # =====================================


    def cerrar(self):


        self.corriendo = False

        self.estado = "Cerrado"



        print()

        print(
            "🛑 Cerrando juego..."
        )


        print(
            "💾 Guardando información..."
        )


        print(
            "✅ Juego cerrado correctamente"
        )









def main():


    juego = SupervivenciaGame()



    try:

        juego.iniciar()



    except Exception as error:


        print()

        print(
            "❌ Error:",
            error
        )



    finally:


        if juego.estado != "Cerrado":

            juego.cerrar()








if __name__ == "__main__":

    main()