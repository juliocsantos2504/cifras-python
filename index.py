#funcão para cifra de Cesar
def cifra_cesar(mensagem, deslocamento, modo):
    resultado = ""

    for caractere in mensagem:
        if caractere.isalpha():
            base = ord('A') if caractere.isupper() else ord('a')

            if modo == "cripto":
                nova_letra = chr((ord(caractere) - base + deslocamento) % 26 + base)
            elif modo == "descripto":
                nova_letra = chr((ord(caractere) - base - deslocamento) % 26 + base)

            resultado += nova_letra
        else:
            resultado += caractere

    return resultado

#função para cifra de transposição
def cifra_transposicao(mensagem, chave, modo):
    mensagem = mensagem.replace(" ", "").upper()

    if modo == "cripto":
        sobra = len(mensagem) % chave
        if sobra != 0:
            mensagem += "X" * (chave - sobra)
        texto_cifrado = ""
        for col in range(chave):
            for i in range(col, len(mensagem), chave):
                texto_cifrado += mensagem[i]
        return texto_cifrado

    elif modo == "descripto":
        linhas = len(mensagem) // chave
        colunas = []
        index = 0
        for c in range(chave):
            colunas.append(mensagem[index:index+linhas])
            index += linhas

        texto_plano = ""
        for i in range(linhas):
            for c in range(chave):
                texto_plano += colunas[c][i]

        return texto_plano

    else:
        return "Modo inválido! Use 'cripto' ou 'descripto'."
    
while True:
    print("Selecione a sua criptografia:\n(1) Cifra de César\n(2) Substituição\n(3) Transposição")
    tipo = int(input())


    match tipo:
        case 1:
            while True:
            
                print("\n--- CIFRA DE CÉSAR ---")
                print("1 - COMO FUNCIONA\n2 - CRIPTOGRAFAR\n3 - DESCRIPTOGRAFAR\n0 - SAIR")
                try:
                    opcao = int(input("Escolha uma opção: "))
                
                except ValueError:
                    print("Digite um número válido!")
                    continue
                print("- - - - - - - - - - - -")
                
                match opcao:
                    case 1:
                        print("\nCifra de César")
                        print("Substitui cada letra por outra, deslocando um número fixo de posições no alfabeto.")
                        print("Exemplo: Com deslocamento de +3")
                        print("A → D, B → E, C → F, etc.")
                        print("Mensagem: ATAQUE → DWDTXH")
                        continue
                                        
                    case 2:
                        frase = input("Digite uma frase para fazer a criptografia: ")
                        deslocamento = int(input("Digite um número inteiro para o deslocamento: "))
                        resultado = cifra_cesar(frase, deslocamento, "cripto")
                        print("🔒 Mensagem criptografada: ", resultado)
                        continue
                    case 3:
                        frase = input("Digite a frase criptografada: ")
                        deslocamento = int(input("Digite o deslocamento usado na criptografia: "))
                        resultado = cifra_cesar(frase, deslocamento, "descripto")
                        print("🔓 Mensagem descriptografada: ", resultado)
                        continue    
                    case 0: 
                        
                        print("Voltando ao menu principal...")
                        print("- - - - - - - - - - - -")
                        break

          #-----------SUBSTITUIÇAO----------------      

        case 2:
            while True:        
                alf_original = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
                alf_cifra    = ['q','w','e','r','t','y','u','i','o','p','a','s','d','f','g','h','j','k','l','z','x','c','v','b','n','m']
                            # ordem do alfabeto cifrado na ordem das letras do teclado

                #--------Criptografar----------
                def criptografar(texto):    #define a função
                    resultado = ""    
                    for letra in texto:
                        letra = letra.lower()    #deixa todas as letras em minusculo
                        if letra in alf_original:
                            indice = alf_original.index(letra)   # acha a posicao da letra no vetor
                            resultado += alf_cifra[indice]   #acha a letra correspondente no outro vetor
                        else:
                            resultado += letra
                    return resultado

                #-----------Descriptografar-----------
                def descriptografar(texto_cf):
                    resultado = ""
                    for letra in texto_cf:
                        letra = letra.lower()
                        if letra in alf_cifra:
                            indice = alf_cifra.index(letra)
                            resultado += alf_original[indice]
                        else:
                            resultado += letra
                    return resultado

                #--------------para o usuario------------
                funcao = int(input("Qual função deseja utilizar? \n[1] - Como funciona? \n[2] - Criptografar \n[3] - Descriptografar\n[0] - SAIR "))
                print("- - - - - - - - - - - -")
                if funcao == 1:
                    print("É um método de criptografia que substitui as letras por outras previamente definidas. \nExemplo: \nO <- F \nS <- G \nS <- G \nO <- F \n")

                elif funcao == 2:
                    mensagem = input("Digite um texto para ser critografado: ")
                    texto_cf = criptografar(mensagem)
                    print("Texto original:", mensagem)
                    print("🔒 Texto criptografado:", texto_cf)
                    opcao = int(input("Deseja descriptografar? \n[1] - sim \n[2] - não\n"))
                    if opcao == 1:
                        texto_original = descriptografar(texto_cf)
                        print("🔓 Texto descriptografado:", texto_original)

                elif funcao == 3:
                    mensagem = input("Digite um texto: ")
                    texto_original = descriptografar(mensagem)
                    print("🔒 Texto criptografado:", mensagem)
                    print("🔓 Texto descriptografado:", texto_original)

                elif funcao == 0: 
                    
                    print("Voltando para o menu principal...")
                    print("- - - - - - - - - - - -")
                    break

                else:
                    print("Opção inválida.")
        case 3: 
            while True:
                print("\n--- TRANSPOSICAO ---")
                print("1 - COMO FUNCIONA\n2 - CRIPTOGRAFAR\n3 - DESCRIPTOGRAFAR\n0 - SAIR")
                print("- - - - - - - - - - - -")
                try:
                    opcao = int(input("Escolha uma opção: "))
                
                except ValueError:
                    print("Digite um número válido!")
                    continue
                match opcao:
                    case 1:
                        print("\nCIFRA DE TRANSPOSIÇÃO")
                        print("As letras não mudam, mas a ORDEM delas é alterada conforme um padrão.")
                        print("Exemplo: inverter blocos de 4 letras")
                        print("Mensagem: ATAQUEAOAMANHECER")
                        print("Blocos: ATAQ | UEAO | AMAN | HECE | R")
                        print("Resultado: QATA | OEAU | NAMA | ECEH | R → QATAOEAUNAMAECEHR")
                        print("")
                        continue

                    case 2:
                        frase = input("Digite uma frase para criptografar: ")
                        chave = int(input("Digite um número inteiro (tamanho do bloco): "))
                        resultado = cifra_transposicao(frase, chave, "cripto")
                        print("🔐 Mensagem criptografada:", resultado)
                        continue
                    case 3:
                        frase = input("Digite a frase criptografada: ")
                        try:
                            chave = int(input("Digite a chave usada na criptografia: "))
                        except ValueError:
                            print("Chave inválida! Use um número inteiro.")
                        else:
                            resultado = cifra_transposicao(frase, chave, "descripto")
                            resultado = resultado.rstrip("X")
                        print("🔓 Mensagem descriptografada:", resultado)
                        continue
                    case 0: 
                        print("- - - - - - - - - - - -")
                        print("Voltando para o menu principal...")
                        print("- - - - - - - - - - - -")
                        break
                    
