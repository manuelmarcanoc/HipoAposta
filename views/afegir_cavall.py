import tkinter as tk
from tkinter import ttk, messagebox
from models.cavall import Cavall
from datetime import datetime

# Try to import DateEntry, fallback to Entry if not available
try:
    from tkcalendar import DateEntry
    HAS_TKCALENDAR = True
except ImportError:
    HAS_TKCALENDAR = False

class AfegirCavallDialog:
    def __init__(self, parent):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("Afegir Cavall")
        self.dialog.geometry("600x700")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.setup_ui()

    def setup_ui(self):
        # Frame con scroll
        canvas = tk.Canvas(self.dialog)
        scrollbar = ttk.Scrollbar(self.dialog, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        # Título
        ttk.Label(scrollable_frame, text="Afegir Nou Cavall",
                 font=("Arial", 14, "bold")).grid(row=0, column=0, columnspan=2, pady=10)

        # Campos del formulario
        row = 1

        # Nombre *
        ttk.Label(scrollable_frame, text="Nom *:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.nom_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.nom_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Fecha nacimiento
        ttk.Label(scrollable_frame, text="Data Naixement (YYYY-MM-DD):").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        if HAS_TKCALENDAR:
            self.data_naixement = DateEntry(scrollable_frame, width=37, background='darkblue',
                                            foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        else:
            self.data_naixement = ttk.Entry(scrollable_frame, width=40)
            self.data_naixement.insert(0, datetime.now().strftime('%Y-%m-%d'))
            
        self.data_naixement.grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Raza
        ttk.Label(scrollable_frame, text="Raça:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.raca_var = tk.StringVar()
        races = ["Pura Sang", "Quarter Horse", "Àrab", "Trotador", "Andalús", "Frisó", "Altra"]
        ttk.Combobox(scrollable_frame, textvariable=self.raca_var, values=races, width=37).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Sexo
        ttk.Label(scrollable_frame, text="Sexe:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.sexe_var = tk.StringVar()
        ttk.Combobox(scrollable_frame, textvariable=self.sexe_var,
                    values=["Mascle", "Femella", "Castrat"], width=37).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Color
        ttk.Label(scrollable_frame, text="Color:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.color_var = tk.StringVar()
        colors = ["Negre", "Marró", "Blanc", "Gris", "Alatzà", "Bai"]
        ttk.Combobox(scrollable_frame, textvariable=self.color_var, values=colors, width=37).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Altura
        ttk.Label(scrollable_frame, text="Altura (mans):").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.altura_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.altura_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Peso
        ttk.Label(scrollable_frame, text="Pes (kg):").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.pes_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.pes_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Estado
        ttk.Label(scrollable_frame, text="Estat:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.estat_var = tk.StringVar(value="Actiu")
        estats = ["Actiu", "Retirat", "En entrenament", "Lesionat", "Venut"]
        ttk.Combobox(scrollable_frame, textvariable=self.estat_var, values=estats, width=37).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Microchip
        ttk.Label(scrollable_frame, text="Microxip:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.microxip_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.microxip_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Pasaporte
        ttk.Label(scrollable_frame, text="Passaport:").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.passaport_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.passaport_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Precio compra
        ttk.Label(scrollable_frame, text="Preu Compra (€):").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        self.preu_var = tk.StringVar()
        ttk.Entry(scrollable_frame, textvariable=self.preu_var, width=40).grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Fecha compra
        ttk.Label(scrollable_frame, text="Data Compra (YYYY-MM-DD):").grid(row=row, column=0, sticky="e", padx=5, pady=5)
        if HAS_TKCALENDAR:
            self.data_compra = DateEntry(scrollable_frame, width=37, background='darkblue',
                                         foreground='white', borderwidth=2, date_pattern='yyyy-mm-dd')
        else:
            self.data_compra = ttk.Entry(scrollable_frame, width=40)
            self.data_compra.insert(0, datetime.now().strftime('%Y-%m-%d'))
            
        self.data_compra.grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Observaciones
        ttk.Label(scrollable_frame, text="Observacions:").grid(row=row, column=0, sticky="ne", padx=5, pady=5)
        self.observacions_text = tk.Text(scrollable_frame, width=30, height=5)
        self.observacions_text.grid(row=row, column=1, padx=5, pady=5)
        row += 1

        # Botones
        button_frame = ttk.Frame(scrollable_frame)
        button_frame.grid(row=row, column=0, columnspan=2, pady=20)

        ttk.Button(button_frame, text="Guardar", command=self.guardar).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Cancel·lar", command=self.dialog.destroy).pack(side="left", padx=5)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def get_date_value(self, widget):
        if HAS_TKCALENDAR:
            return widget.get_date()
        else:
            val = widget.get()
            if not val: return None
            try:
                return datetime.strptime(val, '%Y-%m-%d').date()
            except ValueError:
                return None

    def guardar(self):
        # Validar nombre
        if not self.nom_var.get().strip():
            messagebox.showerror("Error", "El nom del cavall és obligatori")
            return

        try:
            # Get dates
            data_naix = self.get_date_value(self.data_naixement)
            data_comp = self.get_date_value(self.data_compra)

            # Crear objeto cavall
            cavall = Cavall(
                nom=self.nom_var.get().strip(),
                data_naixement=data_naix,
                raca=self.raca_var.get(),
                sexe=self.sexe_var.get(),
                color=self.color_var.get(),
                altura=float(self.altura_var.get()) if self.altura_var.get() else None,
                pes=float(self.pes_var.get()) if self.pes_var.get() else None,
                estat=self.estat_var.get(),
                microxip=self.microxip_var.get(),
                passaport=self.passaport_var.get(),
                preu_compra=float(self.preu_var.get()) if self.preu_var.get() else None,
                data_compra=data_comp,
                observacions=self.observacions_text.get("1.0", "end-1c")
            )

            cavall.guardar()
            messagebox.showinfo("Èxit", "Cavall afegit correctament")
            self.dialog.destroy()

        except ValueError as e:
            messagebox.showerror("Error", f"Error en els valors numèrics: {str(e)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar el cavall: {str(e)}")
