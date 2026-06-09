Reconhecimento Facial
Você foi contratado para desenvolver parte de um sistema de reconhecimento facial. O sistema utiliza um descritor de imagens que transforma uma imagem de rosto em uma lista com 10 valores reais, sendo que esses valores representam características extraídas da imagem. Seu objetivo é implementar um programa que, dada a representação de uma imagem de consulta, identifique quais candidatos de uma base de dados podem corresponder à pessoa da foto.

A comparação é feita pela diferença absoluta, calculada posição por posição, entre os valores da imagem de consulta e os valores da imagem do candidato. Um candidato será considerado válido se as duas regras abaixo forem satisfeitas:

Dado um valor L indicando a diferença máxima absoluta permitida, deve existir pelo menos S posições com a diferença menor ou igual a L.

Dada uma lista de posições específicas, a diferença absoluta nessas posições deve ser obrigatoriamente menor ou igual a L.

Caso a representação de um candidato obedeça às duas regras, ele será considerado um possível postulante a ser a pessoa retratada na imagem de consulta.

O programa deverá ler os dados de entrada conforme descrito a seguir:

Primeira linha: um número real representando L.
Segunda linha: um número inteiro representando S.
Terceira linha: uma sequência de números inteiros separados por espaço, correspondentes às posições específicas que devem ser obrigatoriamente verificadas (valores entre 1 e 10, sendo 1 a primeira posição da lista).
Quarta linha: dez números reais separados por espaço, representando a lista de características da imagem de consulta.
Quinta linha: um número inteiro N, indicando a quantidade de candidatos a serem analisados.
Próximas N linhas: representação de cada candidato (do candidato 1 ao candidato N), sendo que cada linha contém dez números reais separados por espaço.
Como saída, o programa deverá informar quais candidatos são considerados possíveis correspondentes à imagem de consulta. Imprima uma linha no formato Candidato i para cada candidato identificado, em que i é o índice do candidato. A impressão deve seguir a ordem de entrada, isto é, do candidato 1 até o candidato N. Caso nenhum candidato satisfaça os critérios estabelecidos, o programa deverá imprimir Nenhum candidato identificado..

Exemplos de entradas e saídas esperadas pelo seu programa:

Teste 01
Entrada

1.2
4
1 7
2.3 -4.1 0.3 0.6 1.9 -2.2 9.0 3.3 8.1 -2.0
3
1.7 -4.0 5.0 2.2 4.9 0.5 8.5 5.3 2.1 -1.2
0.1 -3.5 1.1 0.7 2.4 -1.5 7.5 2.2 7.5 -1.5
1.8 -2.2 -2.5 0.5 -1.2 0.2 8.9 1.1 5.4 0.0

Saída

Candidato 1
Teste 02
Entrada

1.2
4
2 5
2.3 -4.1 0.3 0.6 1.9 -2.2 9.0 3.3 8.1 -2.0
3
1.7 -4.0 5.0 2.2 4.9 0.5 8.5 5.3 2.1 -1.2
0.1 -3.5 1.1 0.7 2.4 -1.5 7.5 2.2 7.5 -1.5
1.8 -2.2 -2.5 0.5 -1.2 0.2 8.9 1.1 5.4 0.0

Saída

Candidato 2
Teste 03
Entrada

1.2
9
2 5
2.3 -4.1 0.3 0.6 1.9 -2.2 9.0 3.3 8.1 -2.0
3
1.7 -4.0 5.0 2.2 4.9 0.5 8.5 5.3 2.1 -1.2
0.1 -3.5 1.1 0.7 2.4 -1.5 7.5 2.2 7.5 -1.5
1.8 -2.2 -2.5 0.5 -1.2 0.2 8.9 1.1 5.4 0.0

Saída

Nenhum candidato identificado.
