META = 1000
META_MINIMA = 700

media_vendas = []
total_vendas = []

for i in range(3):
    print(f'\nVENDEDOR {i+1}')
    qtd = int(input('Quantidade de vendas: '))

    vendas = []

    for n in range(qtd):
        valor = float(input(f'Informe o valor {n+1}: '))
        vendas.append(valor)

        total = sum(vendas)
        media = total / qtd

        total_vendas.append(total)
        media_vendas.append(media)

        print('\nRESULTADOS')
        for i, total in enumerate(total_vendas):
            #print(f'Posição {i}, valor: {total}')
            print(f'Vendedor {i+1}')
            print(f'Total das vendas {total_vendas [i]}')
            print(f'Media das vendas {media-vendas[i]}')

            if total >= META:
                print('MEta Batida')
            elif total >= META_MINIMA
                print('Atingiu a meta mínima')
            else: 
                print('Não Bateu as metas')


#print(f'Total {total_vendas}')
#print(f'Média {media_vendas}')


