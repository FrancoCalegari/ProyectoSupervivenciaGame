# 🧟 SupervivenciaGame
# Sistema de Combate Mejorado
# BUILD BASE COMBATE
# Versión: v0.2.0


import random


class Combate:


    def __init__(
        self,
        jugador
    ):

        self.jugador = jugador

        self.enemigo_actual = None


        # Estados:
        # Exploracion
        # Combate
        # Victoria
        # Derrota

        self.estado = "Exploracion"


        # Estadísticas

        self.golpes_realizados = 0

        self.ataques_recibidos = 0

        self.enemigos_derrotados = 0

        self.criticos_realizados = 0



        # Configuración

        self.probabilidad_critico = 15

        self.multiplicador_critico = 2

        self.experiencia_recompensa = 25





    # --------------------------------
    # Iniciar combate
    # --------------------------------


    def iniciar_combate(
        self,
        enemigo
    ):


        self.enemigo_actual = enemigo

        self.estado = "Combate"



        print("=" * 50)

        print("⚔️ COMBATE INICIADO")

        print("=" * 50)


        print(
            f"🧍 {self.jugador.nombre}"
        )


        print(
            f"🧟 {enemigo.nombre}"
        )





    # --------------------------------
    # Ataque con arma
    # --------------------------------


    def atacar_con_arma(
        self,
        arma
    ):


        if not self.combate_activo():

            return



        # Obtener daño del arma

        daño = getattr(
            arma,
            "daño",
            5
        )



        critico = False



        posibilidad = random.randint(
            1,
            100
        )



        if posibilidad <= self.probabilidad_critico:


            daño *= self.multiplicador_critico

            critico = True

            self.criticos_realizados += 1



            print(
                "💥 GOLPE CRÍTICO"
            )





        print(
            f"🔫 {arma.nombre} "
            f"causa {daño} daño"
        )



        if critico:

            print(
                "🔥 Impacto crítico realizado"
            )



        self.enemigo_actual.recibir_daño(
            daño
        )



        self.golpes_realizados += 1



        self.comprobar_estado()






    # --------------------------------
    # Ataque cuerpo a cuerpo
    # --------------------------------


    def ataque_cuerpo_a_cuerpo(
        self
    ):


        if not self.combate_activo():

            return



        daño = 15



        print(
            f"👊 Golpe cuerpo a cuerpo: {daño}"
        )



        self.enemigo_actual.recibir_daño(
            daño
        )



        self.golpes_realizados += 1



        self.comprobar_estado()






    # --------------------------------
    # Recibir ataque enemigo
    # --------------------------------


    def recibir_ataque(
        self
    ):


        if self.enemigo_actual is None:

            return



        daño = self.enemigo_actual.daño



        print(
            f"🧟 Ataque enemigo: {daño} daño"
        )



        self.jugador.recibir_danio(
            daño
        )



        self.ataques_recibidos += 1



        if self.jugador.vida <= 0:

            self.derrota()






    # --------------------------------
    # Comprobar combate
    # --------------------------------


    def comprobar_estado(
        self
    ):


        if self.enemigo_actual:

            if self.enemigo_actual.vida <= 0:

                self.victoria()





    # --------------------------------
    # Victoria
    # --------------------------------


    def victoria(
        self
    ):


        print("=" * 50)

        print("🏆 ENEMIGO DERROTADO")

        print("=" * 50)



        self.estado = "Victoria"



        self.enemigos_derrotados += 1



        print(
            f"⭐ +{self.experiencia_recompensa} experiencia"
        )



        self.jugador.ganar_experiencia(
            self.experiencia_recompensa
        )





    # --------------------------------
    # Derrota
    # --------------------------------


    def derrota(
        self
    ):


        print("=" * 50)

        print("☠️ JUGADOR DERROTADO")

        print("=" * 50)



        self.estado = "Derrota"







    # --------------------------------
    # Estado del combate
    # --------------------------------


    def combate_activo(
        self
    ):


        if self.enemigo_actual is None:


            print(
                "❌ No hay enemigo"
            )


            return False



        if self.estado != "Combate":


            print(
                "❌ No estás en combate"
            )


            return False



        return True






    # --------------------------------
    # Estadísticas
    # --------------------------------


    def mostrar_estadisticas(
        self
    ):


        print("=" * 50)

        print("📊 ESTADÍSTICAS DE COMBATE")

        print("=" * 50)



        print(
            f"👊 Golpes realizados: {self.golpes_realizados}"
        )


        print(
            f"💥 Golpes críticos: {self.criticos_realizados}"
        )


        print(
            f"🧟 Enemigos derrotados: {self.enemigos_derrotados}"
        )


        print(
            f"🛡️ Ataques recibidos: {self.ataques_recibidos}"
        )


        print(
            f"Estado: {self.estado}"
        )





    # --------------------------------
    # Reiniciar combate
    # --------------------------------


    def finalizar(
        self
    ):


        self.enemigo_actual = None

        self.estado = "Exploracion"


        print(
            "✅ Combate finalizado"
        )