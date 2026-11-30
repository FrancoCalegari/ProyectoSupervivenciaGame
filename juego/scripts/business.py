# 🧟 SupervivenciaGame
# Sistema de Negocios y Ciudad Viva
# Build 0.5.2
# Versión v0.5.2


class Negocio:


    def __init__(
        self,
        nombre,
        tipo,
        dueño=None
    ):


        # =========================
        # INFORMACIÓN DEL NEGOCIO
        # =========================

        self.nombre = nombre

        self.tipo = tipo

        self.dueño = dueño



        # =========================
        # ESTADO
        # =========================

        self.abierto = False

        self.estado = "Funcionando"



        # =========================
        # HORARIOS
        # =========================

        self.hora_apertura = 8

        self.hora_cierre = 18



        # =========================
        # PERSONAS
        # =========================

        self.empleados = []

        self.clientes = []



        # =========================
        # INVENTARIO
        # =========================

        self.inventario = {

            "Comida": 50,

            "Bebidas": 50,

            "Herramientas": 10

        }



        # =========================
        # SEGURIDAD
        # =========================

        self.seguridad = 50

        self.daño = 0



        # =========================
        # HISTORIAL
        # =========================

        self.eventos = []





    # =================================
    # ACTUALIZAR HORARIO
    # =================================


    def actualizar_hora(
        self,
        hora
    ):


        if (
            hora >= self.hora_apertura
            and hora < self.hora_cierre
        ):


            if not self.abierto:

                self.abrir()



        else:


            if self.abierto:

                self.cerrar()






    # =================================
    # ABRIR NEGOCIO
    # =================================


    def abrir(
        self
    ):


        self.abierto = True


        print(
            f"🏪 {self.nombre} abrió"
        )


        self.registrar_evento(
            "Negocio abierto"
        )







    # =================================
    # CERRAR NEGOCIO
    # =================================


    def cerrar(
        self
    ):


        self.abierto = False


        print(
            f"🔒 {self.nombre} cerró"
        )


        self.registrar_evento(
            "Negocio cerrado"
        )






    # =================================
    # AGREGAR EMPLEADO
    # =================================


    def agregar_empleado(
        self,
        npc
    ):


        self.empleados.append(
            npc
        )


        print(
            f"👷 {npc.nombre} trabaja en {self.nombre}"
        )







    # =================================
    # CLIENTE ENTRA
    # =================================


    def agregar_cliente(
        self,
        npc
    ):


        if self.abierto:


            self.clientes.append(
                npc
            )


            print(
                f"👥 {npc.nombre} entró a {self.nombre}"
            )


        else:


            print(
                "❌ Negocio cerrado"
            )






    # =================================
    # VENTA
    # =================================


    def vender(
        self,
        producto
    ):


        if not self.abierto:


            print(
                "❌ Negocio cerrado"
            )

            return False




        if producto in self.inventario:


            if self.inventario[producto] > 0:


                self.inventario[producto] -= 1


                print(
                    f"🛒 Vendido: {producto}"
                )


                return True



        print(
            "❌ Producto agotado"
        )


        return False






    # =================================
    # ROBO
    # =================================


    def robo(
        self,
        atacante
    ):


        print(
            f"🚨 Robo en {self.nombre}"
        )


        self.seguridad -= 20



        self.registrar_evento(
            f"Robo realizado por {atacante}"
        )



        if self.seguridad <= 0:


            self.estado = "Abandonado"


            print(
                "🏚️ Negocio abandonado"
            )







    # =================================
    # ATAQUE ZOMBIE
    # =================================


    def ataque_zombie(
        self,
        cantidad
    ):


        print(
            f"🧟 Ataque zombie en {self.nombre}"
        )



        self.daño += cantidad * 10



        self.seguridad -= cantidad * 5



        self.registrar_evento(
            f"Ataque zombie: {cantidad} zombies"
        )



        if self.seguridad <= 0:


            self.estado = "Destruido"

            self.abierto = False


            print(
                "💀 Negocio destruido"
            )







    # =================================
    # REPARAR
    # =================================


    def reparar(
        self
    ):


        self.daño = 0

        self.seguridad = 50

        self.estado = "Funcionando"



        print(
            f"🔨 {self.nombre} reparado"
        )






    # =================================
    # EVENTOS
    # =================================


    def registrar_evento(
        self,
        evento
    ):


        self.eventos.append(
            evento
        )






    # =================================
    # MOSTRAR ESTADO
    # =================================


    def mostrar_estado(
        self
    ):


        print("=" * 60)

        print(
            "🏪 NEGOCIO"
        )

        print("=" * 60)


        print(
            "Nombre:",
            self.nombre
        )


        print(
            "Tipo:",
            self.tipo
        )


        print(
            "Estado:",
            self.estado
        )


        print(
            "Abierto:",
            self.abierto
        )


        print(
            "Seguridad:",
            self.seguridad
        )


        print(
            "Empleados:",
            len(self.empleados)
        )


        print(
            "Clientes:",
            len(self.clientes)
        )


        print(
            "Inventario:",
            self.inventario
        )


        print("=" * 60)