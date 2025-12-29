aluno = ""
notas_aluno = []


#entrada usuário 
nome_aluno = input("Digite o nome do aluno: ")
nota_1 = input("Informe a primeira nota: ")
nota_2 = input("Informe a segunda nota: ")
nota_3 = input("Informe a terceira nota: ")
nota_4 = input("Informe a quarta nota: ")


#conversão e formatação
nome_aluno = nome_aluno.strip().title()
nota_1 = float(nota_1.strip())
nota_2 = float(nota_2.strip())
nota_3 = float(nota_3.strip())
nota_4 = float(nota_4.strip())


#adicionando na lista 
aluno = nome_aluno
notas_aluno.append(nota_1)
notas_aluno.append(nota_2)
notas_aluno.append(nota_3)
notas_aluno.append(nota_4)


#cálculos
total_notas = sum(notas_aluno)
quantidade_notas = len(notas_aluno)
maior_nota = max(notas_aluno)
menor_nota = min(notas_aluno)
media_notas = total_notas / quantidade_notas


#ordenando em ordem crescente a lista
notas_aluno.sort()

#exibindo na tela
mensagem_final = f"""
Aluno: {aluno}
Notas registradas: {notas_aluno}
Total das notas: {total_notas:.2f}
Quantidade de notas: {quantidade_notas}
Maior nota: {maior_nota:.2f}
Menor nota: {menor_nota:.2f}
Média final: {media_notas:.2f}
"""

print(mensagem_final)
