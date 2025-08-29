while True:
    senha = int(input())

    if senha == 2002:
        print("Acesso Permitido")
        break  # Sai do loop quando a senha estiver correta

    print("Senha Invalida")  # Exibe a mensagem para senhas erradas