# 🧟 SupervivenciaGame
# Sistema de Armas Mejorado
# BUILD SISTEMA DE ARMAS
# Versión: v0.2.0


class Arma:


    def __init__(
        self,
        nombre,
        tipo,
        daño,
        peso,
        rareza="Común",
        durabilidad=100,
        municion=0,
        capacidad=0
    ):


        # Información básica

        self.nombre = nombre

        self.tipo = tipo

        # Ej:
        # Pistola
        # Rifle
        # Cuchillo
        # Hacha

        self.daño = daño

        self.peso = peso

        self.rareza = rareza



        # Estado

        self.durabilidad = durabilidad



        # Munición

        self.municion = municion

        self.capacidad = capacidad



        # Estado del arma

        self.equipada = False





    # =========================
    # Equipar arma
    # =========================


    def equipar(
        self
    ):

        self.equipada = True


        print(
            f"🔫 {self.nombre} equipada"
        )





    # =========================
    # Desequipar arma
    # =========================


    def desequipar(
        self
    ):

        self.equipada = False


        print(
            f"📦 {self.nombre guardada"
        )





    # =========================
    # Atacar
    # =========================


    def usar(
        self
    ):


        if self.durabilidad <= 0:


            print(
                "❌ El arma está rota"
            )


            return 0




        # Armas con munición

        if self.capacidad > 0:


            if self.municion <= 0:


                print(
                    "❌ Sin munición"
                )


                return 0



            self.municion -= 1



            print(
                f"💥 Disparo realizado con {self.nombre}"
            )



        else:


            print(
                f"⚔️ Ataque con {self.nombre}"
            )



        self.desgastar(
            1
        )


        return self.daño





    # =========================
    # Recargar
    # =========================


    def recargar(
        self,
        cantidad
    ):


        if self.capacidad <= 0:


            print(
                "❌ Esta arma no usa munición"
            )


            return



        self.municion += cantidad



        if self.municion > self.capacidad:


            self.municion = self.capacidad



        print(
            f"🔋 {self.nombre} munición: {self.municion}/{self.capacidad}"
        )





    # =========================
    # Desgaste
    # =========================


    def desgastar(
        self,
        cantidad
    ):


        self.durabilidad -= cantidad



        if self.durabilidad < 0:

            self.durabilidad = 0





    # =========================
    # Reparar
    # =========================


    def reparar(
        self,
        cantidad=100
    ):


        self.durabilidad += cantidad



        if self.durabilidad > 100:

            self.durabilidad = 100



        print(
            f"🔧 {self.nombre} reparada"
        )





    # =========================
    # Mejoras futuras
    # =========================


    def modificar(
        self,
        mejora
    ):


        print(
            f"⚙️ Modificación aplicada: {mejora}"
        )





    # =========================
    # Mostrar información
    # =========================


    def mostrar(
        self
    ):


        print("=" * 50)

        print(
            f"🔫 Arma: {self.nombre}"
        )


        print(
            f"Tipo: {self.tipo}"
        )


        print(
            f"Daño: {self.daño}"
        )


        print(
            f"Peso: {self.peso} kg"
        )


        print(
            f"Rareza: {self.rareza}"
        )


        print(
            f"Durabilidad: {self.durabilidad}%"
        )


        if self.capacidad > 0:


            print(
                f"Munición: {self.municion}/{self.capacidad}"
            )


        print("=" * 50)





    # =========================
    # Guardado
    # =========================


    def to_dict(
        self
    ):


        return {


            "nombre": self.nombre,

            "tipo": self.tipo,

            "daño": self.daño,

            "peso": self.peso,

            "rareza": self.rareza,

            "durabilidad": self.durabilidad,

            "municion": self.municion,

            "capacidad": self.capacidad


        }





    @classmethod
    def from_dict(
        cls,
        datos
    ):


        return cls(

            datos["nombre"],

            datos["tipo"],

            datos["daño"],

            datos["peso"],

            datos["rareza"],

            datos["durabilidad"],

            datos["municion"],

            datos["capacidad"]

        )