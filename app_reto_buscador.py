"""El Reto del Buscador - minijuego educativo con un modelo de ML.

Pantallas:
  1. Menú: título, tres categorías y tres botones de nivel por categoría.
  2. Pregunta: 3 preguntas por nivel; el jugador escribe su descripción y el
     modelo (Machine Learning for Kids, vía modelo_AB.classify) decide a qué
     categoría de búsqueda apunta.
  3. Resultado: puntaje del nivel y desbloqueo del siguiente (> 70 puntos).
"""

import re
import threading
import tkinter as tk

from preguntas import PREGUNTAS

try:
    import modelo_AB            # tu archivo de conexión con el modelo
except Exception as error:      # sin el archivo la interfaz sigue abriendo
    modelo_AB = None
    ERROR_IMPORT = error
else:
    ERROR_IMPORT = None

# ---------- Paleta ----------
C_CLARO = "#98DAD2"
C_MEDIO_CLARO = "#74C8B9"
C_MEDIO = "#4EB5AC"
C_OSCURO_MEDIO = "#469D84"
C_OSCURO = "#2A685F"
BLANCO = "#FFFFFF"
NEGRO = "#000000"

# ---------- Reglas del juego ----------
UMBRAL_PUNTOS = 70          # hay que superar este puntaje para desbloquear
NIVELES = 3
PREGUNTAS_POR_NIVEL = 3
PUNTOS_POR_ACIERTO = [33, 33, 34]   # suman 100 con 3 aciertos

CATEGORIAS = {
    "algoritmo_ciego": "Búsqueda no informada",
    "algotirmo_informado": "Búsqueda informada",
    "algoritmo_evolutivo": "Búsqueda metaheurística",
}

# ---------- Conexión con el modelo ----------
def limpiar_texto(texto):
    """El modelo se entrenó sin números ni caracteres especiales."""
    texto = re.sub(r"[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def clasificar(texto):
    """Devuelve (etiqueta, confianza 0-100) usando modelo_AB.classify.

    Acepta el formato habitual de Machine Learning for Kids: una lista de
    diccionarios con 'class_name' y 'confidence' (el primero es el mejor).
    """
    if modelo_AB is None:
        raise RuntimeError(f"No se pudo importar modelo_AB: {ERROR_IMPORT}")
    respuesta = modelo_AB.classify(texto)

    if isinstance(respuesta, dict) and "class_name" in respuesta:
        respuesta = [respuesta]
    if isinstance(respuesta, (list, tuple)) and respuesta \
            and isinstance(respuesta[0], dict):
        mejor = max(respuesta, key=lambda r: r.get("confidence", 0))
        return mejor["class_name"], float(mejor.get("confidence", 0))
    if isinstance(respuesta, (list, tuple)) and len(respuesta) >= 2:
        return str(respuesta[0]), float(respuesta[1])
    raise ValueError(f"Formato de respuesta no reconocido: {respuesta!r}")


class RetoBuscador(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("El reto del buscador")
        self.geometry("960x600")
        self.minsize(820, 540)
        self.configure(bg=C_CLARO)

        # mejor puntuación por categoría y nivel (0 = sin intentar)
        self.puntuaciones = {c: [0] * NIVELES for c in CATEGORIAS}
        self.botones = {c: [] for c in CATEGORIAS}

        # estado de la partida en curso
        self.cat = None
        self.nivel = None
        self.idx = 0
        self.puntos = 0
        self.respondida = False

        self.contenedor = tk.Frame(self, bg=C_CLARO)
        self.contenedor.pack(fill="both", expand=True)
        self.mostrar_menu()

    # =====================================================================
    # Pantalla 1: menú
    # =====================================================================
    def mostrar_menu(self):
        self._limpiar()
        self.botones = {c: [] for c in CATEGORIAS}

        self._encabezado("El reto del buscador", tam=30, pad=22)

        tk.Label(
            self.contenedor,
            text="Elige un tipo de algoritmo y supera cada nivel con más de "
                 f"{UMBRAL_PUNTOS} puntos para desbloquear el siguiente.",
            font=("Segoe UI", 12), bg=C_CLARO, fg=NEGRO,
            wraplength=800, pady=16,
        ).pack()

        fila = tk.Frame(self.contenedor, bg=C_CLARO)
        fila.pack(expand=True, fill="both", padx=30, pady=(0, 30))
        for i in range(len(CATEGORIAS)):
            fila.columnconfigure(i, weight=1, uniform="col")
        fila.rowconfigure(0, weight=1)

        for col, (clave, titulo) in enumerate(CATEGORIAS.items()):
            tarjeta = tk.Frame(fila, bg=C_MEDIO_CLARO,
                               highlightthickness=2,
                               highlightbackground=C_OSCURO_MEDIO)
            tarjeta.grid(row=0, column=col, sticky="nsew", padx=12, pady=6)

            tk.Label(
                tarjeta, text=titulo, font=("Segoe UI", 16, "bold"),
                bg=C_OSCURO_MEDIO, fg=BLANCO, pady=14, wraplength=240,
            ).pack(fill="x")

            zona = tk.Frame(tarjeta, bg=C_MEDIO_CLARO)
            zona.pack(expand=True)
            for nivel in range(1, NIVELES + 1):
                b = tk.Button(
                    zona, text=f"Nivel {nivel}",
                    font=("Segoe UI", 11, "bold"), width=11, pady=3,
                    relief="flat", cursor="hand2",
                    command=lambda c=clave, n=nivel: self.iniciar_nivel(c, n),
                )
                b.pack(pady=(7, 0))
                mejor = self.puntuaciones[clave][nivel - 1]
                tk.Label(
                    zona,
                    text=f"Mejor: {mejor} pts" if mejor else " ",
                    font=("Segoe UI", 9), bg=C_MEDIO_CLARO, fg=NEGRO,
                ).pack()
                self.botones[clave].append(b)

        self._actualizar_botones()

    def _nivel_desbloqueado(self, clave, nivel):
        """Nivel 1 siempre; los demás si el anterior superó el umbral."""
        if nivel == 1:
            return True
        return self.puntuaciones[clave][nivel - 2] > UMBRAL_PUNTOS

    def _actualizar_botones(self):
        for clave, lista in self.botones.items():
            for i, boton in enumerate(lista):
                if self._nivel_desbloqueado(clave, i + 1):
                    boton.config(state="normal", bg=C_OSCURO, fg=BLANCO,
                                 activebackground=C_OSCURO_MEDIO,
                                 activeforeground=BLANCO)
                else:
                    boton.config(state="disabled", bg=C_CLARO,
                                 disabledforeground="#5E7F7A")

    # =====================================================================
    # Pantalla 2: preguntas
    # =====================================================================
    def iniciar_nivel(self, clave, nivel):
        self.cat, self.nivel = clave, nivel
        self.idx, self.puntos = 0, 0
        self.mostrar_pregunta()

    def mostrar_pregunta(self):
        self._limpiar()
        self.respondida = False
        texto_pregunta = PREGUNTAS[self.cat][self.nivel][self.idx]

        self._encabezado(f"{CATEGORIAS[self.cat]} - Nivel {self.nivel}",
                         tam=22, pad=16)

        barra = tk.Frame(self.contenedor, bg=C_CLARO)
        barra.pack(fill="x", padx=40, pady=(14, 0))
        tk.Label(barra, text=f"Pregunta {self.idx + 1} de {PREGUNTAS_POR_NIVEL}",
                 font=("Segoe UI", 12, "bold"), bg=C_CLARO, fg=NEGRO
                 ).pack(side="left")
        tk.Label(barra, text=f"Puntos: {self.puntos}",
                 font=("Segoe UI", 12, "bold"), bg=C_CLARO, fg=NEGRO
                 ).pack(side="right")

        tk.Label(
            self.contenedor, text=texto_pregunta,
            font=("Segoe UI", 15, "bold"), bg=C_MEDIO, fg=BLANCO,
            wraplength=800, justify="left", padx=20, pady=16,
        ).pack(fill="x", padx=40, pady=14)

        tk.Label(
            self.contenedor,
            text="Escribe tu respuesta con tus propias palabras, sin "
                 "mencionar el nombre del algoritmo:",
            font=("Segoe UI", 11), bg=C_CLARO, fg=NEGRO,
        ).pack(anchor="w", padx=40)

        self.caja = tk.Text(
            self.contenedor, height=5, font=("Segoe UI", 12), wrap="word",
            bg=BLANCO, fg=NEGRO, relief="flat", padx=10, pady=8,
            highlightthickness=2, highlightbackground=C_OSCURO_MEDIO,
            highlightcolor=C_OSCURO,
        )
        self.caja.pack(fill="x", padx=40, pady=(4, 10))
        self.caja.focus_set()

        self.btn_enviar = tk.Button(
            self.contenedor, text="Enviar", font=("Segoe UI", 12, "bold"),
            bg=C_OSCURO, fg=BLANCO, activebackground=C_OSCURO_MEDIO,
            activeforeground=BLANCO, relief="flat", padx=24, pady=6,
            cursor="hand2", command=self.enviar,
        )
        self.btn_enviar.pack()

        self.lbl_estado = tk.Label(
            self.contenedor, text="", font=("Segoe UI", 12, "bold"),
            bg=C_CLARO, fg=NEGRO, wraplength=800, pady=8,
        )
        self.lbl_estado.pack()
        self.lbl_detalle = tk.Label(
            self.contenedor, text="", font=("Segoe UI", 11),
            bg=C_CLARO, fg=NEGRO, wraplength=800,
        )
        self.lbl_detalle.pack()

        self.btn_siguiente = tk.Button(
            self.contenedor, font=("Segoe UI", 12, "bold"),
            bg=C_OSCURO_MEDIO, fg=BLANCO, activebackground=C_OSCURO,
            activeforeground=BLANCO, relief="flat", padx=24, pady=6,
            cursor="hand2", command=self.siguiente,
        )

        tk.Button(
            self.contenedor, text="Salir al menú", font=("Segoe UI", 10),
            bg=C_CLARO, fg=NEGRO, activebackground=C_MEDIO_CLARO,
            relief="flat", cursor="hand2", command=self.mostrar_menu,
        ).pack(side="bottom", pady=10)

    def enviar(self):
        if self.respondida:
            return
        texto = limpiar_texto(self.caja.get("1.0", "end"))
        if len(texto.split()) < 3:
            self.lbl_estado.config(
                text="Escribe una descripción un poco más completa.",
                fg=NEGRO)
            return

        self.btn_enviar.config(state="disabled")
        self.caja.config(state="disabled")
        self.lbl_estado.config(text="Analizando tu respuesta...", fg=NEGRO)
        self.lbl_detalle.config(text="")

        # la llamada a internet va en un hilo para no congelar la ventana
        def tarea():
            try:
                resultado = clasificar(texto)
                self.after(0, lambda: self._mostrar_resultado(resultado))
            except Exception as e:
                self.after(0, lambda err=e: self._mostrar_error(err))

        threading.Thread(target=tarea, daemon=True).start()

    def _mostrar_error(self, error):
        self.lbl_estado.config(
            text="No pude conectar con el modelo. Revisa tu internet y "
                 "tu archivo modelo_AB.py e inténtalo otra vez.",
            fg="#8B0000")
        self.lbl_detalle.config(text=str(error))
        self.caja.config(state="normal")
        self.btn_enviar.config(state="normal")
        
    def _mostrar_resultado(self, resultado):

        etiqueta, confianza = resultado
        self.respondida = True
        acierto = etiqueta == self.cat

        if acierto:
            self.puntos += PUNTOS_POR_ACIERTO[self.idx]
            self.lbl_estado.config(text="¡Correcto! +"
                                   f"{PUNTOS_POR_ACIERTO[self.idx]} puntos",
                                   fg=C_OSCURO)
        else:
            self.lbl_estado.config(text="Respuesta incorrecta", fg="#8B0000")

        nombre = CATEGORIAS.get(etiqueta, etiqueta)
        self.lbl_detalle.config(
            text=f"Tipo de algoritmo detectado: {nombre}   |   "
                 f"Coincidencia: {confianza:.0f}%")

        ultima = self.idx == PREGUNTAS_POR_NIVEL - 1
        self.btn_siguiente.config(
            text="Ver resultado" if ultima else "Siguiente pregunta")
        self.btn_siguiente.pack(pady=10)

        print(repr(etiqueta), repr(self.cat))

    def siguiente(self):
        if self.idx == PREGUNTAS_POR_NIVEL - 1:
            self.mostrar_final()
        else:
            self.idx += 1
            self.mostrar_pregunta()

    # =====================================================================
    # Pantalla 3: resultado del nivel
    # =====================================================================
    def registrar_puntuacion(self, clave, nivel, puntos):
        """Guarda la mejor puntuación del nivel (desbloquea el siguiente)."""
        actual = self.puntuaciones[clave][nivel - 1]
        self.puntuaciones[clave][nivel - 1] = max(actual, puntos)

    def mostrar_final(self):
        self.registrar_puntuacion(self.cat, self.nivel, self.puntos)
        aprobado = self.puntos > UMBRAL_PUNTOS
        self._limpiar()
        self._encabezado(f"{CATEGORIAS[self.cat]} - Nivel {self.nivel}",
                         tam=22, pad=16)

        tk.Label(self.contenedor, text=f"{self.puntos} puntos",
                 font=("Segoe UI", 44, "bold"), bg=C_CLARO, fg=C_OSCURO
                 ).pack(pady=(40, 6))

        if aprobado and self.nivel < NIVELES:
            msg = f"¡Nivel superado! Se desbloqueó el Nivel {self.nivel + 1}."
        elif aprobado:
            msg = "¡Superaste el último nivel de esta categoría!"
        else:
            msg = (f"Necesitas más de {UMBRAL_PUNTOS} puntos para avanzar. "
                   "¡Inténtalo de nuevo!")
        tk.Label(self.contenedor, text=msg, font=("Segoe UI", 15),
                 bg=C_CLARO, fg=NEGRO, wraplength=700).pack(pady=10)

        botones = tk.Frame(self.contenedor, bg=C_CLARO)
        botones.pack(pady=30)
        estilo = dict(font=("Segoe UI", 12, "bold"), relief="flat",
                      padx=20, pady=8, cursor="hand2", fg=BLANCO,
                      bg=C_OSCURO, activebackground=C_OSCURO_MEDIO,
                      activeforeground=BLANCO)
        tk.Button(botones, text="Reintentar nivel",
                  command=lambda: self.iniciar_nivel(self.cat, self.nivel),
                  **estilo).pack(side="left", padx=8)
        if aprobado and self.nivel < NIVELES:
            tk.Button(botones, text="Siguiente nivel",
                      command=lambda: self.iniciar_nivel(self.cat,
                                                         self.nivel + 1),
                      **estilo).pack(side="left", padx=8)
        tk.Button(botones, text="Volver al menú", command=self.mostrar_menu,
                  **estilo).pack(side="left", padx=8)

    # ---------- utilidades ----------
    def _encabezado(self, texto, tam, pad):
        f = tk.Frame(self.contenedor, bg=C_OSCURO)
        f.pack(fill="x")
        tk.Label(f, text=texto, font=("Segoe UI", tam, "bold"),
                 bg=C_OSCURO, fg=BLANCO, pady=pad).pack()

    def _limpiar(self):
        for w in self.contenedor.winfo_children():
            w.destroy()


if __name__ == "__main__":
    RetoBuscador().mainloop()