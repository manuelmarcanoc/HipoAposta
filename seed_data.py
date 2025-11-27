from models.cavall import Cavall
from datetime import date

def seed():
    print("Creating tables...")
    Cavall.crear_taula()
    
    print("Checking existing data...")
    existing = Cavall.obtenir_tots()
    if existing:
        print(f"Database already has {len(existing)} horses. Skipping seed.")
        return

    print("Seeding data...")
    horses = [
        Cavall(nom="Relámpago", raca="Pura Sang", sexe="Mascle", color="Negre", 
               data_naixement=date(2018, 5, 15), estat="Actiu", altura=1.65, pes=500),
        Cavall(nom="Estrella", raca="Àrab", sexe="Femella", color="Blanc", 
               data_naixement=date(2019, 3, 20), estat="Actiu", altura=1.55, pes=450),
        Cavall(nom="Tornado", raca="Andalús", sexe="Mascle", color="Gris", 
               data_naixement=date(2015, 8, 10), estat="Retirat", altura=1.60, pes=520),
        Cavall(nom="Furia", raca="Quarter Horse", sexe="Femella", color="Marró", 
               data_naixement=date(2020, 1, 5), estat="En entrenament", altura=1.58, pes=480),
        Cavall(nom="Spirit", raca="Mustang", sexe="Mascle", color="Bai", 
               data_naixement=date(2017, 11, 30), estat="Actiu", altura=1.62, pes=490),
    ]
    
    for h in horses:
        h.guardar()
        print(f"Added horse: {h.nom}")
        
    print("Done!")

if __name__ == "__main__":
    seed()
