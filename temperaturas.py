#Projeto de análise de dados meteorológicos de uma cidade em 2021 (janeiro a dezembro) 

print('Informe a temperatura do mês 1(Janeiro) em Celsius: ')
temp1= float(input().replace(',', '.'))

print('Informe a temperatura do mês 2(Fevereiro) em Celsius: ')
temp2= float(input().replace(',', '.'))

print('Informe a temperatura do mês 3(Março) em Celsius: ')
temp3= float(input().replace(',', '.'))

print('Informe a temperatura do mês 4(Abril) em Celsius: ')
temp4= float(input().replace(',', '.'))

print('Informe a temperatura do mês 5(Maio) em Celsius: ')
temp5= float(input().replace(',', '.'))

print('Informe a temperatura do mês 6(Junho) em Celsius: ')
temp6= float(input().replace(',', '.'))

print('Informe a temperatura do mês 7(Julho) em Celsius: ')
temp7= float(input().replace(',', '.'))

print('Informe a temperatura do mês 8(Agosto) em Celsius: ')
temp8= float(input().replace(',', '.'))

print('Informe a temperatura do mês 9(Setembro) em Celsius: ')
temp9= float(input().replace(',', '.'))

print('Informe a temperatura do mês 10(Outubro) em Celsius: ')
temp10= float(input().replace(',', '.'))

print('Informe a temperatura do mês 11(Novembro) em Celsius: ')
temp11= float(input().replace(',', '.'))

print('Informe a temperatura do mês 12(Dezembro) em Celsius: ')
temp12= float(input().replace(',', '.'))

#verificar se temperaturas estão no intervalo de -60 a +50:
if (temp1 > 50 or temp1 < -60 or
   temp2 > 50 or temp2 < -60 or
   temp3 > 50 or temp3 < -60 or 
   temp4 > 50 or temp4 < -60 or
   temp5 > 50 or temp5 < -60 or
   temp6 > 50 or temp6 < -60 or
   temp7 > 50 or temp7 < -60 or
   temp8 > 50 or temp8 < -60 or
   temp9 > 50 or temp9 < -60 or
   temp10 > 50 or temp10 < -60 or 
   temp11 > 50 or temp11 < -60 or
   temp12 > 50 or temp12 < -60) : print('Erro! As temperaturas precisam estar entre -60 e 50 graus Celsius!')
else : 
    #calcular a média de temperatura máxima anual:
    media= (temp1 + temp2 + temp3 + temp4 + temp5 + temp6 + temp7 + temp8 + temp9 + temp10 + temp11 + temp12) / 12

    #calcular a quantidade de meses escaldantes: 
    escaldantes= 0
    if temp1 > 33 : escaldantes= escaldantes + 1
    if temp2 > 33 : escaldantes= escaldantes + 1
    if temp3 > 33 : escaldantes= escaldantes + 1
    if temp4 > 33 : escaldantes= escaldantes + 1
    if temp5 > 33 : escaldantes= escaldantes + 1
    if temp6 > 33 : escaldantes= escaldantes + 1
    if temp7 > 33 : escaldantes= escaldantes + 1
    if temp8 > 33 : escaldantes= escaldantes + 1
    if temp9 > 33 : escaldantes= escaldantes + 1
    if temp10 > 33 : escaldantes= escaldantes + 1
    if temp11 > 33 : escaldantes= escaldantes + 1
    if temp12 > 33 : escaldantes= escaldantes + 1

    #calcular o mês mais escaldante:
    maisEscaldante= temp1
    mesMaisEscaldante = "Janeiro"
    if temp2 > maisEscaldante : 
        maisEscaldante = temp2
        mesMaisEscaldante = "Fevereiro"
    if temp3 > maisEscaldante : 
        maisEscaldante = temp3
        mesMaisEscaldante = "Março"
    if temp4 > maisEscaldante : 
        maisEscaldante = temp4
        mesMaisEscaldante = "Abril"
    if temp5 > maisEscaldante : 
        maisEscaldante = temp5
        mesMaisEscaldante = "Maio"
    if temp6 > maisEscaldante : 
        maisEscaldante = temp6
        mesMaisEscaldante = "Junho"
    if temp7 > maisEscaldante : 
        maisEscaldante = temp7
        mesMaisEscaldante = "Julho"
    if temp8 > maisEscaldante : 
        maisEscaldante = temp8
        mesMaisEscaldante = "Agosto"
    if temp9 > maisEscaldante : 
        maisEscaldante = temp9
        mesMaisEscaldante = "Setembro"
    if temp10 > maisEscaldante : 
        maisEscaldante = temp10
        mesMaisEscaldante = "Outubro"
    if temp11 > maisEscaldante : 
        maisEscaldante = temp11
        mesMaisEscaldante = "Novembro"
    if temp12 > maisEscaldante : 
        maisEscaldante = temp12
        mesMaisEscaldante = "Dezembro"
        
    #calcular o mês menos quente do ano:
    menosQuente= temp1
    mesMenosQuente = "Janeiro"
    if temp2 < menosQuente : 
        menosQuente = temp2
        mesMenosQuente = "Fevereiro"
    if temp3 < menosQuente : 
        menosQuente = temp3
        mesMenosQuente = "Março"
    if temp4 < menosQuente : 
        menosQuente = temp4
        mesMenosQuente = "Abril"
    if temp5 < menosQuente : 
        menosQuente = temp5
        mesMenosQuente = "Maio"
    if temp6 < menosQuente : 
        menosQuente = temp6
        mesMenosQuente = "Junho"
    if temp7 < menosQuente : 
        menosQuente = temp7
        mesMenosQuente = "Julho"
    if temp8 < menosQuente : 
        menosQuente = temp8
        mesMenosQuente = "Agosto"
    if temp9 < menosQuente : 
        menosQuente = temp9
        mesMenosQuente = "Setembro"
    if temp10 < menosQuente : 
        menosQuente = temp10
        mesMenosQuente = "Outubro"
    if temp11 < menosQuente : 
        menosQuente = temp11
        mesMenosQuente = "Novembro"
    if temp12 < menosQuente : 
        menosQuente = temp12
        mesMenosQuente = "Dezembro"
    
    #print do resultado final: 
    print(f'A média de temperatura no ano é {media:.2f}')
    print(f'A quantidade de meses escaldantes é {escaldantes}')
    print(f'O mês mais escaldante do ano foi {mesMaisEscaldante}')
    print(f'O mês menos quente do ano foi {mesMenosQuente}')



