import math
assinantes = int(input('Digite a qtd de assinantes: '))
mensalidade  = float(input('Digite o valor da mensalidade: '))
taxa = float(input( 'Digite a taxa de crenscimento mensal %: '))
meses = int(input('Digite a qtd de meses de projeção: '))
assinantes_finais = assinantes * math.pow((1 + taxa), meses)
receita_final = assinantes_finais * mensalidade 
print(f'Assinantes estimados: {assinantes_finais:.0f}')
print(f'(Receita estimada: R$ {receita_final:.2f}')
