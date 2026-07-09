import desenhos as d
import fileHandler as fH
from random import choice

#trazendo as palavras para uma lista
def jogar():
    lista_palavras = []
    arquivo = fH.abrirArquivoLeitura('palavras.txt')
    for linha in arquivo:
        palavra = linha.strip()
        lista_palavras.append(palavra)

    #sorteando uma palavra
    palavra_sorteada = choice(lista_palavras)

    #limpeza da tela
    for i in range(50):
        print()

    #criação de listas de controle
    digitadas = []
    acertos = []
    erros = 0

    #nome do jogador
    nome = input('Digite seu nome: ')

    #lógica do jogo
    while True:
        #colocando palavra secreta na tela
        adivinha = d.imprimir_palavra_secreta(palavra_sorteada, acertos)

        #vitória
        if adivinha == palavra_sorteada:
            print('Você acertou!')
            break

        #tentativas
        tentativa = input('\nDigite uma letra: ').lower().strip()
        if tentativa in digitadas:
            print('Você já usou esta letra!')
            continue
        else:
            digitadas.append(tentativa)
            if tentativa in palavra_sorteada:
                acertos.append(tentativa)
            else:
                erros += 1
                print('Você errou!')

        #boneco
        score = d.desenhar_forca(erros)

        #fim do jogo
        if erros == 6:
            print('Enforcado!')
            print(f'A palavra correta era {palavra_sorteada}.')
            break

    fH.inserir_score('score.txt', nome, score)