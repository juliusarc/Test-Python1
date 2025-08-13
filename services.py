import sqlite3
from typing import Union

# Operações para Estudantes
def create_student(name: str, email: str) -> Union[int, None]:
    """Adiciona um novo estudante"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO students (name, email) VALUES (?, ?)",
            (name.strip(), email.strip().lower())
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.IntegrityError:
        print(f"❌ Email '{email}' já existe!")
        return None
    finally:
        conn.close()

def delete_student(student_id: int) -> bool:
    """Remove um estudante e suas matrículas"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
        conn.commit()
        return cursor.rowcount > 0  # Retorna True se algo foi deletado
    except sqlite3.Error as e:
        print(f"❌ Erro ao deletar estudante: {e}")
        return False
    finally:
        conn.close()

# Operações para Cursos
def create_course(title: str, description: str = None) -> Union[int, None]:
    """Adiciona um novo curso"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO courses (title, description) VALUES (?, ?)",
            (title.strip(), description.strip() if description else None)
        )
        conn.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        print(f"❌ Erro ao criar curso: {e}")
        return None
    finally:
        conn.close()

def delete_course(course_id: int) -> bool:
    """Remove um curso e suas matrículas"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Erro ao deletar curso: {e}")
        return False
    finally:
        conn.close()

# Operações para Matrículas
def enroll_student(student_id: int, course_id: int) -> bool:
    """Adiciona uma matrícula"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError as e:
        if "UNIQUE" in str(e):
            print("❌ Estudante já matriculado neste curso!")
        elif "FOREIGN KEY" in str(e):
            print("❌ Estudante ou curso não existe!")
        return False
    finally:
        conn.close()

def unenroll_student(student_id: int, course_id: int) -> bool:
    """Remove uma matrícula"""
    conn = sqlite3.connect("university.db")
    try:
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM enrollments WHERE student_id = ? AND course_id = ?",
            (student_id, course_id)
        )
        conn.commit()
        return cursor.rowcount > 0
    except sqlite3.Error as e:
        print(f"❌ Erro ao cancelar matrícula: {e}")
        return False
    finally:
        conn.close()