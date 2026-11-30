# ==========================================
# STREAMBOX
# BUILD 2.5.8.2
# PAYMENT CENTER ESTABLE
# ==========================================

import customtkinter as ctk

from historial import HistorialStreamBox



class PaymentCenter(ctk.CTkFrame):


    def __init__(
            self,
            parent,
            contenido,
            metodo_pago,
            confirmar_callback,
            volver_callback=None
    ):


        super().__init__(
            parent,
            fg_color="#101824"
        )


        self.contenido = contenido

        self.confirmar_callback = confirmar_callback

        self.volver_callback = volver_callback


        self.metodo_seleccionado = ctk.StringVar(
            value=""
        )


        self.total = 0


        self.crear_inicio()



    # ======================================
    # PANTALLA INICIAL
    # ======================================

    def crear_inicio(self):


        self.limpiar()



        ctk.CTkLabel(
            self,
            text="🤖 STREAMBOX PAYMENT CENTER",
            font=(
                "Arial",
                34,
                "bold"
            ),
            text_color="#48CAE4"
        ).pack(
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



        precio = float(
            self.contenido.get(
                "precio",
                "0"
            ).replace(
                "$",
                ""
            )
        )


        iva = precio * 0.21


        self.total = precio + iva



        ctk.CTkLabel(
            panel,
            text=
            f"""
🧾 RESUMEN DE COMPRA

🎬 {self.contenido.get("nombre","")}

💰 Precio:
${precio}

🧾 IVA:
${round(iva,2)}

TOTAL:
${round(self.total,2)}
""",
            font=(
                "Arial",
                18
            )
        ).pack(
            pady=20
        )



        ctk.CTkLabel(
            panel,
            text="Seleccionar método de pago",
            font=(
                "Arial",
                20,
                "bold"
            )
        ).pack(
            pady=15
        )



        opciones = [

            (
                "💳 Tarjeta Digital",
                "Tarjeta"
            ),

            (
                "📱 StreamBox Pay",
                "StreamBox Pay"
            ),

            (
                "💎 Saldo StreamBox",
                "Saldo StreamBox"
            ),

            (
                "🏦 Transferencia bancaria",
                "Transferencia"
            )

        ]



        for texto, valor in opciones:


            ctk.CTkRadioButton(
                panel,
                text=texto,
                variable=self.metodo_seleccionado,
                value=valor,
                font=(
                    "Arial",
                    16
                )
            ).pack(
                pady=8,
                anchor="w",
                padx=20
            )



        self.estado = ctk.CTkLabel(
            panel,
            text="Esperando selección..."
        )


        self.estado.pack(
            pady=15
        )



        ctk.CTkButton(
            panel,
            text="➡ Continuar",
            command=self.continuar
        ).pack(
            pady=10
        )



        ctk.CTkButton(
            panel,
            text="⬅ Volver",
            command=self.volver
        ).pack(
            pady=10
        )



    # ======================================
    # CONTINUAR
    # ======================================

    def continuar(self):


        metodo = self.metodo_seleccionado.get()



        if metodo == "":


            self.estado.configure(
                text="⚠ Seleccione un método de pago"
            )


            return



        self.procesar_pago(
            metodo
        )



    # ======================================
    # PROCESAMIENTO
    # ======================================

    def procesar_pago(
            self,
            metodo
    ):


        self.limpiar()



        ctk.CTkLabel(
            self,
            text="💳 PROCESANDO PAGO",
            font=(
                "Arial",
                32,
                "bold"
            ),
            text_color="#48CAE4"
        ).pack(
            pady=30
        )



        self.estado = ctk.CTkLabel(
            self,
            text="🤖 AURA iniciando..."
        )


        self.estado.pack(
            pady=20
        )



        self.barra = ctk.CTkProgressBar(
            self,
            width=400
        )


        self.barra.set(
            0
        )


        self.barra.pack(
            pady=20
        )



        self.pasos = [

            (
                "🔎 Verificando compra...",
                0.25
            ),

            (
                "🔐 Validando seguridad...",
                0.50
            ),

            (
                "💳 Procesando pago...",
                0.75
            ),

            (
                "✅ Pago autorizado",
                1
            )

        ]



        self.ejecutar(
            0
        )



    def ejecutar(
            self,
            indice
    ):


        if indice < len(self.pasos):


            texto, valor = self.pasos[indice]


            self.estado.configure(
                text="🤖 AURA:\n"+texto
            )


            self.barra.set(
                valor
            )


            self.after(
                1200,
                lambda:self.ejecutar(indice+1)
            )


        else:


            self.finalizar()



    # ======================================
    # FINAL
    # ======================================

    def finalizar(self):


        HistorialStreamBox.registrar_venta(
            self.contenido,
            self.metodo_seleccionado.get(),
            f"${round(self.total,2)}"
        )



        if self.confirmar_callback:


            self.confirmar_callback(
                self.contenido,
                self.metodo_seleccionado.get()
            )



    # ======================================
    # UTILIDADES
    # ======================================

    def limpiar(self):


        for widget in self.winfo_children():

            widget.destroy()



    def volver(self):


        if self.volver_callback:

            self.volver_callback()
