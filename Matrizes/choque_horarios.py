def encontrar_choque():
    n = int(input())
    
    dic_indices = {
        "0730": 0, "0820": 1, "0910": 2, "1010": 3, "1100": 4,
        "1330": 5, "1420": 6, "1510": 7, "1620": 8, "1710": 9,
        "1830": 10, "1920": 11, "2020": 12, "2110": 13
    }
    matriz_horarios = [[0 for _ in range(6)] for _ in range(14)]
     for _ in range(n):
        disciplina_info = input().split()
        
        codigo_disciplina = disciplina_info[0]
        horarios = disciplina_info[1:]

        # 2. Percorre os horários da disciplina atual
        for horario_str in horarios:
            # 3. "Desmonta" a string do horário
            dia = int(horario_str[0])
            hora_inicio = horario_str[1:5]
            num_aulas = int(horario_str[5:])

            # 4. Encontra a posição na matriz
            coluna = dia - 2  # Dia 2 -> coluna 0, Dia 3 -> coluna 1, etc.
            linha_inicial = dic_indices[hora_inicio]

            # 5. Preenche os blocos de aula e verifica por choques
            for i in range(num_aulas):
                linha_atual = linha_inicial + i

                # A LÓGICA CENTRAL: Verifica se o horário já está ocupado
                if matriz_horarios[linha_atual][coluna] is not 0:
                    # CHOQUE ENCONTRADO!
                    disciplina_existente = matriz_horarios[linha_atual][coluna]
                    print(f"{disciplina_existente} {codigo_disciplina}")
                    return # Termina a função e o programa

                else:
                    # Se não há choque, ocupa o horário com a disciplina atual
                    matriz_horarios[linha_atual][coluna] = codigo_disciplina

# Chama a função para rodar a lógica
encontrar_primeiro_choque()
    
    
    

