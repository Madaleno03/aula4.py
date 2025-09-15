# Exercicio 1 - aula 54
num = int(input('Digite um numero inteiro: '))

if num:
    print (f'Esse numero {num} e inteiro, parabens!')
    if num % 2 == 0:
        print ('Esse numero e par!')
    else: 
        print  ('Esse numero e impar!')   
else:
    print ('Desculpe, esse numero  nao e inteiro!')              
print('------------------------------------')
