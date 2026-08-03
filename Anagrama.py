import random
import os
import json
import signal
import sys
import time
from simple_term_menu import TerminalMenu
from blessed import Terminal

#Essa função abre o arquivo .json do jogo onde fica armazenada a variável que armazena o valor do maior score
def carregarJson(path="database.json"):

    try:
        if os.path.getsize(path) == 0:
            return 0
    except OSError:
       
        return 0

    
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, ValueError):
        return 0
    except Exception:
        return 0

#Esse comando sempre será chamado quando precisar limpar o terminal
os.system("clear")
#Essa é a variável responsável para podermos usar as funcionalidades da biblioteca "blessed"
interface = Terminal()

#Criei essa função somente porque o atalho "CTRL + C" do terminal não estava funcionando em meu código
def handle_sigint(signum, frame):
    os.system("clear")
    sys.exit(0)

signal.signal(signal.SIGINT, handle_sigint)

#Essa é a função responsável por todas as funcionalidades do jogo
def game():
    #Declarando as variáveis essenciais
    #Quantidade de vidas
    vidas = 3 
    #score
    score = 0
    #melhor score
    mscore = 0
    
    #Isto atribui o valor armazenado no .json à variável de melhor score
    mscore = carregarJson()
    
    #Laço de repetição onde fica o "coração" do jogo
    while True:
        #Tela de game over do jogo
        if vidas == 0:
            os.system("clear")
             
            #Nesta tomada de decisão caso o valor de score seja maior que o valor de mscore, o mscore passar a ter o valor do score
            if score > mscore:
                mscore = score
                #Isto salva o novo valor de mscore no .json
                with open("database.json", "w") as data:
                    json.dump(mscore, data, indent=1)

            print(interface.red(interface.bold("Suas vidas acabaram")))
            print(interface.yellow(interface.bold(f"Sua pontuação: {score}")))
            print(interface.green(interface.bold(f"Melhor pontuação: {mscore}\n")))

            #Essa variável é responsável pela criação das opções de menu  de gamer over usando a biblioteca "simple_term_menu"
            opcaoPerdeu = TerminalMenu(["Novo Jogo", "Voltar ao Menu Inicial", "Sair"])
            #mostra as opções
            escolha = opcaoPerdeu.show()
             
            #Caso usuário selecione "Novo Jogo"
            if escolha == 0: 
                #Reseta as vidas e o score
                vidas = 3
                score = 0
                os.system("clear")    
                #Continua a executar o laço normalmente
                continue

            
            elif escolha == 1:   
                os.system("clear")
                #Retorna ao código principal
                return
            #Caso o usuário selecione "Sair"
            elif escolha == 2:    
                os.system("clear")
                #Sai do código
                exit()

        #Isto abre o arquivo .txt onde estão armazenadas as 200 palavras do jogo
        with open("palavras.txt", encoding="utf-8") as arquivo:
            lista = [linha.strip() for linha in arquivo if linha.strip()]

            #Escolhe uma palavra aleatória da lista
            palavra = random.choice(lista)
            #Pega a palavra e transforma em uma lista de caracteres
            anagrama = list(palavra)
            #Embalha a lista de caracteres
            random.shuffle(anagrama)
            #Transforma em uma nova palavra com os caracteres embaralhados
            anagrama = "".join(anagrama)  

        #Isto é a interface de terminal do jogo usando a biblioteca "blessed"
        print(interface.move(0, 0) + f"Vidas: {' ❤️ ' * vidas}      Score: {score}     Melhor Score: {mscore}")
        print(interface.move(2, 0) + f"Anagrama: {anagrama}")
        print(interface.move(3, 0) + "Qual é a palavra?")
        
        #Esta variável recebe a palavra que o usário digitar
        palavraDigitada = input("Resposta: ")
        caractere1 = palavraDigitada[0]

        #Tomadas de decisões onde identifica se o usuário acertou, errou ou digitou um comando e altera a vida e o score conforme isso
        #Se o usuário acertou
        if palavra == palavraDigitada.lower():
            #Mostra a mensagem confirmando o acerto
            print("\nVocê acertou!")
            #aumenta +10 pontos no score
            score += 10
        #Se digitou /passar
        elif palavraDigitada.lower() == "/passar":
            #Diminui um ponto de vida
            vidas -= 1
            #Mostra a palavra
            print(f'\nA palavra era "{palavra}"')
            #Aguarda 3 segundos e depois retorna ao laço de repetição
            time.sleep(3)
            os.system("clear")
            continue
        #Se digitar /home
        elif palavraDigitada.lower() == "/home":
            os.system("clear")
            #retorna ao código principal
            return
        #Se digitou /sair
        elif palavraDigitada.lower() == "/sair":
            os.system("clear")
            #Para de executar o código
            exit()
        #Se digitou um comando inválido
        elif caractere1 == "/":
            #Diminui um ponto de vida
            vidas -= 1
            #Mostra mensagem de comando inválido
            print(interface.red(interface.bold("\nComando Inválido")))
            #Aguarda 3 segundos e retorna ao laço de repetição
            time.sleep(3)
            os.system("clear")
            continue            
        #Este else é reponsável por quando o usário erra
        else:
            #Mostra a mensagem de erro e depois mostra a palavra
            print("\nVocê errou")
            print(f'A palavra era "{palavra}"\n')
            #Diminui um ponto de vida
            vidas -= 1
        
        #Se acabarem as vidas 
        if vidas == 0:
            #Aguarda 3 segundos e retorna pro laço de repetição onde o game over está logo no início
            time.sleep(3)
            os.system("clear")
            continue

        #Mostra as opções depois do usuário digitar cada palavra
        next = TerminalMenu(["Próximo", "Voltar ao Menu Inicial", "Sair"])

        decisao = next.show()
        #Se selecionado "Próximo"
        if decisao == 0:
            os.system("clear")
            #Volta pro início do laço de repetição
            continue
        #Se selecionado "Voltar ao Menu Inicial"
        elif decisao == 1:
            os.system("clear")
            #Retorna ao código principal
            return 
        #Se selecionado "Sair"
        elif decisao == 2:
            os.system("clear")
            #Para de executar o código
            exit()

#Esta é apenas a função do tutorial do jogo
def tutorial():
    print(interface.cyan(interface.bold(" Como Este Jogo Funciona?")))
    print("""
    Este jogo fornece ao jogador um anagrama. No caso, esse anagrama é uma
    palavra específica que está embaralhada, e o objetivo do jogador é
    descobrir qual é essa palavra.

    O jogador possui 3 vidas em cada partida e, a cada erro, perde uma vida.

    O jogo possui um sistema de pontuação (score).

    A cada acerto, o jogador recebe +10 pontos.

    O jogador também pode tentar ultrapassar seu recorde de maior score.
    \n""")

    print(interface.green(interface.bold(" Alguns Comandos Disponíveis")))
    
    print("""
    /passar: Se você não souber a palavra, pode digitar este comando
             para pulá-la.
             (ATENÇÃO)
             Ao usar este comando, você
             perde uma vida.

    /home: Volta para o menu inicial.

    /sair: Sai do jogo.
          
    Observações:
    Estes comandos devem ser digitados na parte de "Resposta:".

    Os comandos funcionam tanto em CAIXA ALTA quanto em
    caixa baixa.
    """)

    print(interface.red(interface.bold(" ATENÇÃO")))
    print("""
    Se você digitar qualquer coisa após "/"
    que não seja um dos comandos citados acima,
    você perde uma vida.\n""")

    print(interface.magenta(interface.bold(" Feito por Washington Luis\n")))

    voltar = TerminalMenu(["Voltar"])
    decisao = voltar.show()
    
    if decisao == 0:
        os.system("clear")
        return

#Laço de repetição do menu do jogo
while True:
    #Mostra o título do jogo
    print(interface.cyan(interface.bold(
            """                               
        +=====================+ 
        | Desafio do Anagrama | 
        +=====================+
        """)))
    #Mostra como navegar entre as opções 
    print(interface.red(interface.bold("Use ↑ ↓ para navegar e ENTER para selecionar")))

    #Variável responsável pelo menu
    opcao = TerminalMenu(["Jogar", "Como Jogar", "Sair"])

    #Caso "Jogar" seja selecionado
    escolha = opcao.show()
    if escolha == 0:
        os.system("clear")
        #Chama a função do Jogo
        game()
    #Caso "Como Jogar" seja selecionado
    elif escolha == 1:
        os.system("clear")
        #Chama a função do tutorial
        tutorial()
    #Caso "Sair" seja selecionado
    elif escolha == 2:
        os.system("clear")
        #Quebra o laço, assim, saindo do jogo
        break


