import sqlite3

DB_NAME = "inventario.db"

def obtener_conexion():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def inicializar_db():
    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS productos (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            nombre TEXT NOT NULL,
                            cantidad INTEGER NOT NULL CHECK(cantidad >= 0),
                            precio REAL NOT NULL CHECK(precio >= 0)
                        )''')
        conn.commit()
    crear_tabla_usuarios()

def crear_tabla_usuarios():
    with obtener_conexion() as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        ''')
        conn.commit()
