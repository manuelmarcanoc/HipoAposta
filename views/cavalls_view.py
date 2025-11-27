import tkinter as tk
from tkinter import ttk, messagebox
from models.cavall import Cavall

class CavallsView:
    def __init__(self, parent):
        self.parent = parent
        self.frame = ttk.Frame(parent)
        self.setup_ui()
        self.carregar_cavalls()

    def setup_ui(self):
        # Título
        title = ttk.Label(self.frame, text="Gestió de Cavalls",
                         font=("Arial", 16, "bold"))
        title.pack(pady=10)

        # Barra de búsqueda y botones
        top_frame = ttk.Frame(self.frame)
        top_frame.pack(fill="x", padx=20, pady=10)

        # Búsqueda
        search_frame = ttk.Frame(top_frame)
        search_frame.pack(side="left")

        ttk.Label(search_frame, text="Cercar:").pack(side="left", padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', self.filtrar_cavalls)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=30)
        search_entry.pack(side="left", padx=5)

        # Botones
        button_frame = ttk.Frame(top_frame)
        button_frame.pack(side="right")

        ttk.Button(button_frame, text="➕ Afegir Cavall",
                  command=self.afegir_cavall).pack(side="left", padx=5)
        ttk.Button(button_frame, text="✏️ Editar",
                  command=self.editar_cavall).pack(side="left", padx=5)
        ttk.Button(button_frame, text="🗑️ Eliminar",
                  command=self.eliminar_cavall).pack(side="left", padx=5)
        ttk.Button(button_frame, text="🔄 Actualitzar",
                  command=self.carregar_cavalls).pack(side="left", padx=5)
        ttk.Button(button_frame, text="⬇️ Exportar CSV",
                  command=self.exportar_csv).pack(side="left", padx=5)

        # Tabla de caballos
        table_frame = ttk.Frame(self.frame)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Scrollbars
        y_scroll = ttk.Scrollbar(table_frame)
        y_scroll.pack(side="right", fill="y")

        x_scroll = ttk.Scrollbar(table_frame, orient="horizontal")
        x_scroll.pack(side="bottom", fill="x")

        # Treeview
        columns = ("ID", "Nom", "Raça", "Sexe", "Edat", "Estat", "Propietari")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings",
                                yscrollcommand=y_scroll.set,
                                xscrollcommand=x_scroll.set)

        # Configurar columnas
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nom", text="Nom")
        self.tree.heading("Raça", text="Raça")
        self.tree.heading("Sexe", text="Sexe")
        self.tree.heading("Edat", text="Edat")
        self.tree.heading("Estat", text="Estat")
        self.tree.heading("Propietari", text="Propietari")

        self.tree.column("ID", width=50)
        self.tree.column("Nom", width=150)
        self.tree.column("Raça", width=120)
        self.tree.column("Sexe", width=80)
        self.tree.column("Edat", width=60)
        self.tree.column("Estat", width=120)
        self.tree.column("Propietari", width=100)

        y_scroll.config(command=self.tree.yview)
        x_scroll.config(command=self.tree.xview)

        self.tree.pack(fill="both", expand=True)

        # Doble clic para ver detalles (placeholder)
        # self.tree.bind("<Double-1>", self.veure_detalls)

        # Frame de estadísticas
        stats_frame = ttk.LabelFrame(self.frame, text="Estadístiques")
        stats_frame.pack(fill="x", padx=20, pady=10)

        self.stats_label = ttk.Label(stats_frame, text="")
        self.stats_label.pack(pady=5)

    def carregar_cavalls(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Cargar caballos
        cavalls = Cavall.obtenir_tots()
        for cavall in cavalls:
            edat = Cavall.calcular_edat(cavall.get('data_naixement'))
            self.tree.insert("", "end", values=(
                cavall['id'],
                cavall['nom'],
                cavall.get('raca', ''),
                cavall.get('sexe', ''),
                edat if edat is not None else '',
                cavall.get('estat', ''),
                cavall.get('propietari_id', '')
            ))

        # Actualizar estadísticas
        self.actualitzar_estadistiques(cavalls)

    def filtrar_cavalls(self, *args):
        terme = self.search_var.get()

        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        if not terme:
            self.carregar_cavalls()
            return

        # Buscar
        cavalls = Cavall.buscar(terme)
        for cavall in cavalls:
            edat = Cavall.calcular_edat(cavall.get('data_naixement'))
            self.tree.insert("", "end", values=(
                cavall['id'],
                cavall['nom'],
                cavall.get('raca', ''),
                cavall.get('sexe', ''),
                edat if edat is not None else '',
                cavall.get('estat', ''),
                cavall.get('propietari_id', '')
            ))

    def actualitzar_estadistiques(self, cavalls):
        total = len(cavalls)
        actius = sum(1 for c in cavalls if c.get('estat') == 'Actiu')

        self.stats_label.config(
            text=f"Total: {total} cavalls | Actius: {actius}"
        )

    def afegir_cavall(self):
        # Abrir ventana de añadir
        from views.afegir_cavall import AfegirCavallDialog
        dialog = AfegirCavallDialog(self.frame)
        self.frame.wait_window(dialog.dialog)
        self.carregar_cavalls()

    def editar_cavall(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Advertència", "Selecciona un cavall per editar")
            return

        cavall_id = self.tree.item(selected[0])['values'][0]
        from views.editar_cavall import EditarCavallDialog
        dialog = EditarCavallDialog(self.frame, cavall_id)
        self.frame.wait_window(dialog.dialog)
        self.carregar_cavalls()

    def eliminar_cavall(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Advertència", "Selecciona un cavall per eliminar")
            return

        cavall_id = self.tree.item(selected[0])['values'][0]
        cavall_nom = self.tree.item(selected[0])['values'][1]

        if messagebox.askyesno("Confirmar",
                              f"Estàs segur que vols eliminar el cavall '{cavall_nom}'?"):
            Cavall.eliminar(cavall_id)
            messagebox.showinfo("Èxit", "Cavall eliminat correctament")
            self.carregar_cavalls()

    def exportar_csv(self):
        import csv
        from tkinter import filedialog
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv"), ("All Files", "*.*")],
            title="Exportar Cavalls"
        )
        
        if not filename:
            return
            
        try:
            cavalls = Cavall.obtenir_tots()
            if not cavalls:
                messagebox.showinfo("Informació", "No hi ha dades per exportar")
                return
                
            # Get headers from the first dictionary keys
            headers = list(cavalls[0].keys())
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                writer.writeheader()
                for cavall in cavalls:
                    writer.writerow(cavall)
                    
            messagebox.showinfo("Èxit", f"Dades exportades correctament a {filename}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error en exportar: {str(e)}")

    def show(self):
        self.frame.pack(fill="both", expand=True)

    def hide(self):
        self.frame.pack_forget()
