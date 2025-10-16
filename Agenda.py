def adicionar_contato(nome, telefone, email, favoritos=False):
    contato ={"nome": nome, "telefone": telefone, "email": email, "favoritos": favoritos}
    contatos.append(contato)
    return

def exibir_contatos(contatos):
    if not contatos:
        print("Nenhum contato encontrado.")
    else:
        print("\nLista de contatos:")
        for contato in contatos:
            print(f"Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}, Favorito: {'Sim' if contato['favoritos'] else 'Não'}")
    return

def editar_contato(nome_procurado,contatos):
        encontrado = False
        for contato in contatos: 
            if contato['nome'].lower() == nome_procurado.lower():
                encontrado = True
                print("o quer deseja editar?")
                print(f"1 - Nome: {contato['nome']}")
                print(f"2 - Telefone: {contato['telefone']}")
                print(f"3 - Email: {contato['email']}")
                print("4 - Cancelar")
                escolha = input("Escolha uma opção (1-4): ")
                if escolha == '1':
                    novo_nome = input("Digite o novo nome: ")
                    contato['nome'] = novo_nome
                    print("Nome atualizado com sucesso!")
                elif escolha == '2':
                    novo_telefone = input("Digite o novo telefone: ")
                    contato['telefone'] = novo_telefone
                    print("Telefone atualizado com sucesso!")
                elif escolha == '3':
                    novo_email = input("Digite o novo email: ")
                    contato['email'] = novo_email
                    print("Email atualizado com sucesso!")
                elif escolha == '4':
                    print("Edição cancelada.")
                else:
                    print("Opção inválida.")
                break

        if not encontrado:
            print("Contato não encontrado.")
       
def favoritar_contato(nome_procurado, contatos):
    for contato in contatos:
        if contato['nome'].lower() == nome_procurado.lower():
            if contato['favoritos'] == True:
                contato['favoritos'] = False
                print(f"Contato {contato['nome']} foi removido dos favoritos com sucesso!")
            else:
                contato['favoritos'] = True
                print(f"Contato {contato['nome']} favoritado com sucesso!")
            return
    print("Contato não encontrado.")

def exibir_favoritos(contatos):
    favoritos = [contato for contato in contatos if contato['favoritos']]
    if not favoritos:
        print("Nenhum contato favoritado.")
    else:
        print("\nContatos Favoritados:")
        for contato in favoritos:
            print(f"Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")
    return

def deletar_contato(nome_procurado, contatos):
    for contato in contatos:
        if contato['nome'].lower() == nome_procurado.lower():
            contatos.remove(contato)
            print(f"Contato {nome_procurado} excluído com sucesso!")
            return
    print("Contato não encontrado.")

contatos = []

while True:
    print("\n--- AGENDA TELEFÔNICA ---")
    print("1. Adicionar contato")
    print("2. Exibir contatos")
    print("3. Editar contato")
    print("4. Favoritar contato")
    print("5. Exibir contatos favoritados")
    print("6. Excluir contato")
    print("7. Sair")
    
    escolha = input("Escolha uma opção: ")
    
    if escolha == '1':
        nome = input("Nome do contato: ")
        telefone = input("Telefone do contato: ")
        email = input("Email do contato: ")
        adicionar_contato(nome, telefone, email)
        print(f"Contato {nome} adicionado com sucesso!")
    
    elif escolha == '2':
        print("Exibindo todos os contatos...")
        exibir_contatos(contatos)

    
    elif escolha == '3':
        nome = input("Nome do contato a ser editado: ")
        editar_contato(nome, contatos)
    
    
    elif escolha == '4':
        nome = input("Nome do contato a ser favoritado: ")
        favoritar_contato(nome, contatos)

    
    elif escolha == '5':
        print("Exibindo os contatos favoritados...")
        exibir_favoritos(contatos)
    
    elif escolha == '6':
        nome = input("Nome do contato a ser excluído: ")
        deletar_contato(nome, contatos)
    

    elif escolha == '7': 
        print("Saindo da agenda telefônica.")
        break
    
    else:
        print("Opção inválida. Tente novamente.")