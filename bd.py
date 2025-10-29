import sqlite3
import hashlib

DB_PATH = "banco.db"

def init_bd():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''CREATE TABLE IF NOT EXISTS alunos(
                    id TEXT PRIMARY KEY
                );''')
            conn.commit()
            return True
    except:
        return False


def gera_hash(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()

def insert_automatic():
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            for i in range(1,1000):
                hash = gera_hash(f"aluno{i}" + " " + f"{723000+i}")
                cursor.execute("""
                    INSERT INTO alunos (id)
                    VALUES (?)
                """, (hash,))
                conn.commit()
            return True
    except:
        return False




def insert_bd(id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()

            cursor.execute("SELECT id FROM alunos WHERE id = ?", (id,))
            if cursor.fetchone():
                return False

            cursor.execute("""
                INSERT INTO alunos (id)
                VALUES (?)
            """, (id,))
            conn.commit()
            return True
    except:
        return False


def search_bd(id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''SELECT * FROM alunos WHERE id = ?;''', (id,))
            result = cursor.fetchall()
        return result
    except:
        return None
    
def delete_bd(id):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute('''DELETE FROM alunos WHERE id = ?''', (id,))
        if cursor.rowcount > 0:
            return True
        else:
            return False
    except:
        return False