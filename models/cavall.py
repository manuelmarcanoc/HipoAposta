from database import get_connection
from datetime import datetime

class Cavall:
    def __init__(self, id=None, nom="", data_naixement=None, raca="", sexe="",
                 color="", altura=None, pes=None, propietari_id=None,
                 entrenador_id=None, veterinari_id=None, estat="Actiu",
                 preu_compra=None, data_compra=None, microxip="",
                 passaport="", observacions="", foto=""):
        self.id = id
        self.nom = nom
        self.data_naixement = data_naixement
        self.raca = raca
        self.sexe = sexe
        self.color = color
        self.altura = altura
        self.pes = pes
        self.propietari_id = propietari_id
        self.entrenador_id = entrenador_id
        self.veterinari_id = veterinari_id
        self.estat = estat
        self.preu_compra = preu_compra
        self.data_compra = data_compra
        self.microxip = microxip
        self.passaport = passaport
        self.observacions = observacions
        self.foto = foto

    @staticmethod
    def crear_taula():
        """Crea la tabla de caballos si no existe"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cavalls (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT NOT NULL,
                data_naixement DATE,
                raca TEXT,
                sexe TEXT,
                color TEXT,
                altura REAL,
                pes REAL,
                propietari_id INTEGER,
                entrenador_id INTEGER,
                veterinari_id INTEGER,
                estat TEXT DEFAULT 'Actiu',
                preu_compra REAL,
                data_compra DATE,
                microxip TEXT UNIQUE,
                passaport TEXT,
                observacions TEXT,
                foto TEXT,
                data_creacio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                data_modificacio TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        conn.close()

    def guardar(self):
        """Guarda un nuevo caballo en la base de datos"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO cavalls (nom, data_naixement, raca, sexe, color, altura, pes,
                                propietari_id, entrenador_id, veterinari_id, estat,
                                preu_compra, data_compra, microxip, passaport,
                                observacions, foto)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (self.nom, self.data_naixement, self.raca, self.sexe, self.color,
              self.altura, self.pes, self.propietari_id, self.entrenador_id,
              self.veterinari_id, self.estat, self.preu_compra, self.data_compra,
              self.microxip, self.passaport, self.observacions, self.foto))
        self.id = cursor.lastrowid
        conn.commit()
        conn.close()
        return self.id

    @staticmethod
    def obtenir_tots():
        """Obtiene todos los caballos"""
        conn = get_connection()
        # SQLite row factory for dictionary-like access
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM cavalls ORDER BY nom')
        rows = cursor.fetchall()
        # Convert to dict
        cavalls = [dict(row) for row in rows]
        conn.close()
        return cavalls

    @staticmethod
    def obtenir_per_id(cavall_id):
        """Obtiene un caballo por su ID"""
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM cavalls WHERE id = ?', (cavall_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None

    def actualitzar(self):
        """Actualiza los datos de un caballo"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE cavalls SET
                nom = ?, data_naixement = ?, raca = ?, sexe = ?,
                color = ?, altura = ?, pes = ?, propietari_id = ?,
                entrenador_id = ?, veterinari_id = ?, estat = ?,
                preu_compra = ?, data_compra = ?, microxip = ?,
                passaport = ?, observacions = ?, foto = ?,
                data_modificacio = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (self.nom, self.data_naixement, self.raca, self.sexe, self.color,
              self.altura, self.pes, self.propietari_id, self.entrenador_id,
              self.veterinari_id, self.estat, self.preu_compra, self.data_compra,
              self.microxip, self.passaport, self.observacions, self.foto, self.id))
        conn.commit()
        conn.close()

    @staticmethod
    def eliminar(cavall_id):
        """Elimina un caballo"""
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM cavalls WHERE id = ?', (cavall_id,))
        conn.commit()
        conn.close()

    @staticmethod
    def buscar(terme):
        """Busca caballos por nombre, raza o microchip"""
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        terme_like = f'%{terme}%'
        cursor.execute('''
            SELECT * FROM cavalls
            WHERE nom LIKE ? OR raca LIKE ? OR microxip LIKE ?
            ORDER BY nom
        ''', (terme_like, terme_like, terme_like))
        rows = cursor.fetchall()
        cavalls = [dict(row) for row in rows]
        conn.close()
        return cavalls

    @staticmethod
    def calcular_edat(data_naixement):
        """Calcula la edad del caballo"""
        if not data_naixement:
            return None
        avui = datetime.now().date()
        if isinstance(data_naixement, str):
            try:
                data_naixement = datetime.strptime(data_naixement, '%Y-%m-%d').date()
            except ValueError:
                return None # Handle invalid date format gracefully
        
        # If it's already a date object (from python code), use it directly
        # If it came from sqlite as string, it's parsed above.
        
        edat = avui.year - data_naixement.year
        if avui.month < data_naixement.month or (avui.month == data_naixement.month and avui.day < data_naixement.day):
            edat -= 1
        return edat

import sqlite3
