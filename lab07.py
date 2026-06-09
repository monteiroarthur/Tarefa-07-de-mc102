###################################################
# MC102 - Algoritmos e Programação de Computadores
# Laboratório 7 - Reconhecimento Facial
# Nome: Arthur Miguel Monteiro
# RA: 285519
###################################################

# Entrada de dados
L = float(input())
S = int(input())
posicoes = [int(i) for i in input().split()]#posições específicas que devem ser obrigatoriamente verificadas
leitura = [float(i) for i in input().split()] #imagem a ser comparada com os candidatos
N = int(input())

# Cálculo para cada candidato
#matriz? candidatos: salva as caracteristicas de todos os candidatos
lista_candidatos = [] 
for j in range(N):
    candidato = [float(i) for i in input().split()]
    lista_candidatos.append(candidato)

acc_neg_cond1 = 0
acc_neg_cond2 = 0
#Condição 1
for m in range(len(lista_candidatos)):
    dif = 0
    dif_S = 0
    dif_pos = 0
    dif_pos_S = 0
    flag_dif_S = False
    flag_dif_pos_S = False

    for k in range(len(leitura)):
        #for cand in range(len(candidato)):
        #diferença_geral = []
        dif = leitura[k] - lista_candidatos[m][k]
        #diferença_geral.append(dif)
        
        if  L >= dif >= (-1)*L:
            dif_S += 1 #contador de para verificar se existe s posições

    #condição 2
    for o in range(len(posicoes)):
        dif_pos = leitura[posicoes[o] - 1] - lista_candidatos[m][posicoes[o] - 1]
        
        if L >= dif_pos >= (-1)*L:
            dif_pos_S += 1

    #=====Seta as bandeiras para "avisar" ao código que as condições foram atendida======
    if dif_S >= S:
        flag_dif_S = True
    else:
        acc_neg_cond1 += 1 #contador de negação da condição 1


    if dif_pos_S == len(posicoes):
        flag_dif_pos_S = True
    else:
        acc_neg_cond2 +=1
    #====================================================================================

    if flag_dif_S and flag_dif_pos_S:
        print(f"Candidato {m + 1}")

if acc_neg_cond1 == len(lista_candidatos) or acc_neg_cond2 == len(lista_candidatos):
    print("Nenhum candidato identificado.")