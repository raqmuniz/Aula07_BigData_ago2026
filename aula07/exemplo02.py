lista_produtos = ['notebook', 'mouse', 'teclado', 'monitor']
print(f'Lista Inicial: {lista_produtos}')

#Alterando o primeiro elemento
lista_produtos[0] = 'PC Desctop'

#Adicionando um elemento novo na lista
lista_produtos.append('webcan')


#adicionando em uma posição
lista_produtos.insert(2, 'HeadSet')

#removendo um elemento pelo índice (posição)
lista_produtos.pop(1)

#removendo um elemento pelo valor
lista_produtos.remove('teclado')

#lista_produtos.clear() #apaga o conteúdo da lista

del lista_produtos #apaga a lista da memória

print(lista_produtos)