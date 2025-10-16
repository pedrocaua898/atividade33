# Peça o valor que o usuário deseja sacar. O sistema só deve permitir saques múltiplos de 10.
# Caso contrário, exiba “Valor inválido para saque.”
# Se o valor for válido, exiba “Saque autorizado.”

valor = int(input("Insira o valor que deseja sacar: "))

if valor % 10 == 0:
    print("Saque autorizado.")
else:
    print("Valor não identificado para saque.")