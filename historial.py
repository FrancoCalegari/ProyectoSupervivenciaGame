# ==========================================
# STREAMBOX
# BUILD 2.5.8.0
# SALES HISTORY CENTER
# ==========================================

import customtkinter as ctk
import datetime



class HistorialStreamBox(ctk.CTkFrame):


    ventas = []



    def __init__(
            self,
            parent,
            volver_callback=None
    ):


        super().__init__(
            parent,
            fg_color="#101824"
        )


        self.volver_callback = volver_callback


        self.crear_interfaz()



    # ======================================
    # INTERFAZ
    # ======================================

    def crear_interfaz(self):


        titulo = ctk.CTkLabel(
            self,
            text="📊 STREAMBOX SALES HISTORY",
            font=(
                "Arial",
                34,
                "bold"
            ),
            text_color="#48CAE4"
        )


        titulo.pack(
            pady=25
        )



        panel = ctk.CTkScrollableFrame(
            self,
            fg_color="#151A24",
            corner_radius=20
        )


        panel.pack(
            fill="both",
            expand=True,
            padx=40,
            pady=20
        )



        if len(
            self.ventas
        ) == 0:


            ctk.CTkLabel(
                panel,
                text="📭 No hay ventas registradas",
                font=(
                    "Arial",
                    20
                )
            ).pack(
                pady=50
            )



        else:


            for venta in self.ventas:


                self.crear_tarjeta(
                    panel,
                    venta
                )



        boton = ctk.CTkButton(
            self,
            text="⬅ Volver",
            command=self.volver
        )


        boton.pack(
            pady=15
        )



    # ======================================
    # TARJETA VENTA
    # ======================================

    def crear_tarjeta(
            self,
            padre,
            venta
    ):


        tarjeta = ctk.CTkFrame(
            padre,
            fg_color="#202838",
            corner_radius=15
        )


        tarjeta.pack(
            fill="x",
            padx=20,
            pady=10
        )



        texto = f"""
🎫 Ticket:
{venta['ticket']}


🎬 Contenido:
{venta['contenido']}


💰 Total:
{venta['total']}


💳 Método:
{venta['metodo']}


📅 Fecha:
{venta['fecha']}


Estado:
{venta['estado']}
"""


        ctk.CTkLabel(
            tarjeta,
            text=texto,
            justify="left",
            font=(
                "Arial",
                15
            )
        ).pack(
            padx=20,
            pady=20
        )



    # ======================================
    # REGISTRO DE VENTA
    # ======================================

    @classmethod
    def registrar_venta(
            cls,
            contenido,
            metodo,
            total
    ):


        ticket = (
            "SB-"
            +
            datetime.datetime.now().strftime(
                "%H%M%S"
            )
        )


        venta = {


            "ticket":
            ticket,


            "contenido":
            contenido.get(
                "nombre",
                "Sin nombre"
            ),


            "total":
            total,


            "metodo":
            metodo,


            "fecha":
            datetime.datetime.now().strftime(
                "%d/%m/%Y %H:%M"
            ),


            "estado":
            "✅ PAGO APROBADO"

        }



        cls.ventas.append(
            venta
        )



        print(
            "HISTORIAL:",
            venta
        )



    # ======================================
    # VOLVER
    # ======================================

    def volver(self):


        if self.volver_callback:


            self.volver_callback()
