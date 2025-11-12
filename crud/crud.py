import sqlite3
from pathlib import Path

ROOT_DIR = Path(__file__).parent
DB_NAME = "Crud.db"
DB_FILE = ROOT_DIR / DB_NAME
TABLE_NAME = "CRUD"


def conectar():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    return conn, cursor

def criar_tabela():
    conn, cursor = conectar()
    cursor.execute(f'CREATE TABLE IF NOT EXISTS {TABLE_NAME}('
        'id INTEGER PRIMARY KEY AUTOINCREMENT,'
        'name TEXT NOT NULL,'
        'weight REAL'
        ')'
    )

    conn.commit()
    conn.close()

def inserir():
    try:
        conn,cursor = conectar()

        while True:
            nome = input("Digite o nome: ").strip()
            if not nome:
                print("O nome não pode ser vazio!")
                continue
            break
            
        while True:
            peso_str = input("Digite o peso: ").strip()
            
            if not peso_str:
                print("O peso não pode ser vazio!")
                continue

            try:
                peso = float(peso_str)
                break
            except ValueError:
                print("Peso inválido! Digite apenas números.")
                

        sql = f'INSERT INTO {TABLE_NAME} (name, weight) VALUES (?, ?)'
        cursor.execute(sql,(nome, peso))
        conn.commit()
        
        novo_id = cursor.lastrowid
        print(f"\nRegistro inserido: ID {novo_id} - {nome} - {peso}kg")

    except Exception as e:
        print(f"Erro ao inserir registro {e}")
        
    finally:
        conn.close()


def atualizar():
    try:
        conn, cursor = conectar()

        while True:
            id_alvo_str = input("Digite o ID do registro a ser atualizado: ").strip()
            if not id_alvo_str:
                print("O id não pode ser vazio!")
                continue
            
            try:
                id_alvo = int(id_alvo_str)
                break
            except ValueError:
                print("O id deve ser em números!")
                

        while True:
            novo_nome = input("Novo nome: ").strip()
            if not novo_nome:
                print("O nome não pode ser vazio!")
                continue
            break
        
        while True:
            novo_peso_str = input("Digite o novo peso: ").strip()
            if not novo_peso_str:
                print("O peso não pode ser vazio!")
                continue

            try:
                novo_peso = float(novo_peso_str)
                break
            except ValueError:
                print("Novo peso inválido! Digite apenas números.")
            
        sql = f"UPDATE {TABLE_NAME} set name=?, weight=? WHERE id=?"
        cursor.execute(sql, (novo_nome, novo_peso, id_alvo))
        conn.commit()
        
        if cursor.rowcount == 0:
            print("Nenhum registro encontrado com este ID")
        else:
            print(f"\nRegistro {id_alvo} atualizado com sucesso!")

    except Exception as e:
        print(f'Erro ao atualizar registros: {e}')
    finally:
        conn.close()
        
def deletar():
    try:
        conn, cursor = conectar()
        
        while True:
            id_alvo = input("Digite o ID do registro a ser deletado: ").strip()
            
            if not id_alvo.isdigit():
                print("Inválido!")
                continue
            break
            
        sql = f'DELETE FROM {TABLE_NAME} WHERE id=?'
        cursor.execute(sql,(id,))
        conn.commit()
        
        if cursor.rowcount == 0:
            print("Nenhum registro encontrado com esse ID.")
        else:
            print(f"\n Registro {id_alvo} deletado!")
            
    except Exception as e:
        print(f"Erro ao deletar registros: {e}")
    finally:
        conn.close()
        
def listar():
    try:
        conn, cursor = conectar()
        
        while True:
            escolha = input("\nDeseja ver apenas um registro (digite 1) ou todos (digite 2): ").strip()
            if not (escolha == '1' or escolha == '2'):
                print("Escolha apenas uma das opções disponíveis.")
                continue
            break
            
        if escolha == '1':
            id_alvo = input("Digite o ID do registro: ").strip()
                
            sql = f'SELECT * FROM {TABLE_NAME} WHERE id=?'
            cursor.execute(sql,(id_alvo,))
            registro = cursor.fetchone()
            
            if registro:
                _id, name, weight = registro
                print("\n-------------------------")
                print(f"\n Resultado (fetchone):\n ID:{_id} | Nome: {name} | Peso: {weight}")                
            else:
                print("Nenhum registro encontrado com esse ID.")
            print("\n-------------------------\n")
        elif escolha == '2':
            sql = f'SELECT * FROM {TABLE_NAME}'
            cursor.execute(sql)
            
            registros = cursor.fetchall()
            if registros:
                print("\n-------------------------")
                print("\nResultado (fetchall): ")
                for _id, name, weight in registros:
                    print(f"\nID:{_id} | Nome: {name} | Peso: {weight}")
            else:
                print("\n Nenhum registro encontrado.")
            print("\n-------------------------\n")
    except Exception as e:
        print(f'Erro ao listar os registros: {e}')
    finally:
        conn.close()
        
def limpar_tabela():
    try:
        conn, cursor = conectar()

        while True:
            confirmar = input(f"Tem certeza que deseja apagar todos os registros da tabela '{TABLE_NAME}'? (s/n): "
            ).strip().lower()

            if confirmar not in ('s', 'n'):
                print("❌ Opção inválida! Digite apenas 's' para sim ou 'n' para não.")
                continue  

            if confirmar == 'n':
                print("Operação cancelada.")
                conn.close()
                return

            cursor.execute(f'DELETE FROM {TABLE_NAME}')
            cursor.execute(f'DELETE FROM sqlite_sequence WHERE name="{TABLE_NAME}"')
            conn.commit()

            print(f"Todos os registros da tabela '{TABLE_NAME}' foram apagados e o ID foi reiniciado.")
            break

    except Exception as e:
        print(f"'Erro ao limpar a tabela: {e}")
    finally:
        conn.close()
                    
                
def menu():
    criar_tabela()
    while True:
        print("\n-------------Menu CRUD------------------")
        print("1 - Inserir novo registro")
        print("2 - Atualizar registro")
        print("3 - Deletar registro")
        print("4 - Listar registros")
        print("5 - Limpar registros e IDs")
        print("0 - Encerrar")
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao not in ('1','2','3','4','5','0'):
            print("Digite uma opção válida").strip()
            continue
            
        if opcao == '1':
            inserir()
        elif opcao == '2':
            atualizar()
        elif opcao == '3':
            deletar()
        elif opcao == '4':
            listar()
        elif opcao == '5':
            limpar_tabela()
        elif opcao == '0':
            print("Encerrando....")
            break
            
if __name__ == '__main__':
    menu()
