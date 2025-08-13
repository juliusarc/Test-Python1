from database import init_db
from services import create_student, create_course, enroll_student

def main():
    # Inicializa o banco
    init_db()
    
    # Cria exemplos
    alice_id = create_student("Alicee", "aliice@example.com")
    python_id = create_course("Python Básico", "Introdução à programação 2")
    
    if alice_id and python_id:
        if enroll_student(alice_id, python_id):
            print("Matrícula realizada com sucesso!")
        else:
            print("Falha na matrícula")
    else:
        print("Falha ao criar estudante ou curso")

if __name__ == "__main__":
    main()