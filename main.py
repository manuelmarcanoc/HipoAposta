import tkinter as tk
from tkinter import ttk
from models.cavall import Cavall

class MainApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("HipoAposta CRM - Gestió de Cavalls")
        self.root.geometry("1024x768")
        
        # Initialize DB
        self.init_db()
        
        self.setup_ui()
        
    def init_db(self):
        Cavall.crear_taula()
        
    def setup_ui(self):
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill="both", expand=True)
        
        # Sidebar (Menu)
        sidebar = ttk.Frame(main_container, width=200, relief="raised")
        sidebar.pack(side="left", fill="y")
        
        # Content Area
        self.content_frame = ttk.Frame(main_container)
        self.content_frame.pack(side="right", fill="both", expand=True)
        
        # Menu Items
        ttk.Label(sidebar, text="HipoAposta", font=("Arial", 20, "bold")).pack(pady=20)
        
        ttk.Button(sidebar, text="🐴 Cavalls", command=self.show_cavalls).pack(fill="x", padx=10, pady=5)
        # Placeholders for other modules
        ttk.Button(sidebar, text="👥 Propietaris", state="disabled").pack(fill="x", padx=10, pady=5)
        ttk.Button(sidebar, text="👨‍🏫 Entrenadors", state="disabled").pack(fill="x", padx=10, pady=5)
        ttk.Button(sidebar, text="⚕️ Veterinaris", state="disabled").pack(fill="x", padx=10, pady=5)
        
        # Footer
        ttk.Label(sidebar, text="v1.0", foreground="gray").pack(side="bottom", pady=10)
        
        # Load default view
        self.show_cavalls()
        
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
            
    def show_cavalls(self):
        self.clear_content()
        from views.cavalls_view import CavallsView
        view = CavallsView(self.content_frame)
        view.show()

if __name__ == "__main__":
    app = MainApp()
    app.root.mainloop()
