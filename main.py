import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="root",
    database="estoque_loja"
)

print("--- Menu Principal ---")
print("1. Gerentes")
print("2. Setores")
print("3. Fornecedores")
print("4. Produtos")
print("5. Estoque")
print("6. Sair")

while True:
    print("\n")
    op = int(input("Escolha uma opção: "))

    # =============================
    # 1 – GERENTES
    # =============================
    if op == 1:
        print("\n--- Menu Gerentes ---")
        print("1. Listar Gerentes")
        print("2. Inserir Gerente")
        print("3. Editar Gerente")
        print("4. Apagar Gerente")
        print("5. Voltar")

        opc = int(input("Escolha uma opção: "))

        if opc == 1:
            cursorbd = db.cursor()
            cursorbd.execute("SELECT * FROM Tbl_gerentes;")
            for linha in cursorbd.fetchall():
                print(linha)
            cursorbd.close()

        elif opc == 2:
            nome = input("Nome: ")
            tel = input("Telefone: ")
            email = input("Email: ")
            comando = 'INSERT INTO Tbl_gerentes VALUES (NULL,"' + nome + '","' + tel + '","' + email + '")'
            cursorbd = db.cursor()
            cursorbd.execute(comando)
            db.commit()
            cursorbd.close()

        # <<< EDITAR GERENTE (NOVO CÓDIGO) >>>
        elif opc == 3:
            cod = int(input("Código do gerente a editar: "))
            cursorbd = db.cursor()
            cursorbd.execute("SELECT * FROM Tbl_gerentes WHERE Id_gerente=" + str(cod))
            dados = cursorbd.fetchall()

            if not dados:
                print("Gerente não encontrado")
            else:
                atual = dados[0]
                print("\nRegistro atual:", atual)

                nome = input("Novo Nome (" + atual[1] + "): ") or atual[1]
                tel = input("Novo Telefone (" + atual[2] + "): ") or atual[2]
                email = input("Novo Email (" + atual[3] + "): ") or atual[3]

                comando = 'UPDATE Tbl_gerentes SET Nome_gerente="' + nome + '", Telefone_gerente="' + tel + '", Email_gerente="' + email + '" WHERE Id_gerente=' + str(cod)
                cursorbd.execute(comando)
                db.commit()
                print("Gerente atualizado!")
            cursorbd.close()

        elif opc == 4:
            cod = int(input("Código: "))
            cursorbd = db.cursor()
            cursorbd.execute("DELETE FROM Tbl_gerentes WHERE Id_gerente=" + str(cod))
            db.commit()
            cursorbd.close()

        elif opc == 5:
            continue

    # =============================
    # 2 – SETORES
    # =============================
    elif op == 2:
        print("\n--- Menu Setores ---")
        print("1. Listar Setores")
        print("2. Inserir Setor")
        print("3. Editar Setor")
        print("4. Apagar Setor")
        print("5. Voltar")

        opc = int(input("Escolha uma opção: "))

        if opc == 1:
            cursorbd = db.cursor()
            cursorbd.execute("SELECT * FROM Tbl_setores;")
            for linha in cursorbd.fetchall():
                print(linha)
            cursorbd.close()

        elif opc == 2:
            nome = input("Nome do setor: ")
            gerente = input("Código do gerente (ou deixe vazio): ")
            if gerente == "":
                comando = 'INSERT INTO Tbl_setores VALUES (NULL,"' + nome + '",NULL)'
            else:
                comando = 'INSERT INTO Tbl_setores VALUES (NULL,"' + nome + '",