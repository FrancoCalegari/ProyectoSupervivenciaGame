# 🧟 SupervivenciaGame
# Sistema de Guardado Avanzado
# BUILD 0.4.0
# Versión v0.4.0


import json
import os
import datetime



class SistemaGuardado:


    def __init__(
        self,
        carpeta="saves"
    ):


        self.carpeta = carpeta


        if not os.path.exists(
            self.carpeta
        ):

            os.makedirs(
                self.carpeta
            )





    # =========================
    # Crear datos completos
    # =========================


    def crear_datos(
        self,
        jugador,
        mundo
    ):


        datos = {


            "version_guardado": "v0.4.0",



            "fecha_guardado":
                str(datetime.datetime.now()),



            "jugador": {


                "nombre":
                    jugador.nombre,


                "vida":
                    jugador.vida,


                "energia":
                    jugador.energia,


                "hambre":
                    jugador.hambre,


                "sed":
                    jugador.sed,


                "nivel":
                    jugador.nivel,


                "experiencia":
                    jugador.experiencia,


                "posicion":
                    jugador.posicion,


                "zona_actual":
                    jugador.zona_actual,



                "inventario":

                    jugador.inventario.to_dict()

            },





            "mundo": {


                "nombre":
                    mundo.nombre,


                "dia":
                    mundo.dia,


                "hora":
                    mundo.hora,


                "clima":
                    mundo.clima,


                "zombies":
                    len(mundo.zombies)

            },





            "estadisticas": {


                "tiempo_jugado":

                    "0 horas",


                "enemigos_derrotados":

                    0,


                "objetos_encontrados":

                    0

            }





        }


        return datos






    # =========================
    # Guardar partida
    # =========================


    def guardar(
        self,
        slot,
        jugador,
        mundo
    ):


        datos = self.crear_datos(
            jugador,
            mundo
        )



        archivo = os.path.join(

            self.carpeta,

            f"slot_{slot}.json"

        )



        with open(

            archivo,

            "w",

            encoding="utf-8"

        ) as archivo_json:



            json.dump(

                datos,

                archivo_json,

                indent=4,

                ensure_ascii=False

            )



        print(
            f"💾 Partida guardada Slot {slot}"
        )





    # =========================
    # Cargar partida
    # =========================


    def cargar(
        self,
        slot
    ):


        archivo = os.path.join(

            self.carpeta,

            f"slot_{slot}.json"

        )



        if not os.path.exists(
            archivo
        ):


            print(
                "❌ No existe esa partida"
            )


            return None





        with open(

            archivo,

            "r",

            encoding="utf-8"

        ) as archivo_json:



            datos = json.load(
                archivo_json
            )



        print(
            f"📂 Slot {slot} cargado"
        )



        return datos






    # =========================
    # Mostrar slots
    # =========================


    def mostrar_slots(
        self
    ):



        print("=" * 60)

        print(
            "💾 SISTEMA DE PARTIDAS"
        )

        print("=" * 60)



        encontrado = False



        for archivo in os.listdir(
            self.carpeta
        ):



            if archivo.endswith(
                ".json"
            ):



                encontrado = True



                ruta = os.path.join(

                    self.carpeta,

                    archivo

                )



                with open(

                    ruta,

                    "r",

                    encoding="utf-8"

                ) as f:



                    datos = json.load(
                        f
                    )



                print()


                print(
                    f"📁 {archivo}"
                )


                print(
                    f"🧍 Jugador: {datos['jugador']['nombre']}"
                )


                print(
                    f"📅 Día: {datos['mundo']['dia']}"
                )


                print(
                    f"🌦️ Clima: {datos['mundo']['clima']}"
                )


                print(
                    f"🕒 Guardado: {datos['fecha_guardado']}"
                )





        if not encontrado:


            print(
                "No hay partidas guardadas"
            )






    # =========================
    # Eliminar slot
    # =========================


    def eliminar(
        self,
        slot
    ):


        archivo = os.path.join(

            self.carpeta,

            f"slot_{slot}.json"

        )



        if os.path.exists(
            archivo
        ):



            os.remove(
                archivo
            )



            print(
                f"🗑️ Slot {slot} eliminado"
            )



        else:


            print(
                "❌ Slot inexistente"
            )