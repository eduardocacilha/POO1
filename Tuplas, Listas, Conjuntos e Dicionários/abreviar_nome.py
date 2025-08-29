def formatar_nome(nome):
    nome_list = nome.split()
    if len(nome_list) <= 2:
        return nome
    
    primeiro_nome = nome_list[0]
    ultimo_sobrenome = nome_list[-1]
    nomes_meio = nome_list[1:-1]
    
    nome_abreviado = [primeiro_nome]
    
    for partes in nomes_meio:
        if len(partes) > 3:
            nome_abreviado.append(f"{partes[0]}.")  # Corrigido aqui
        else:
            nome_abreviado.append(partes)
                                  
    nome_abreviado.append(ultimo_sobrenome)
    return " ".join(nome_abreviado)

print(formatar_nome(input()))