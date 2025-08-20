sal_hora = float(input("Digite quanto você recebe por hora: "))
hora = float(input("Digite quantas horas você trabalhou nesse mês: ")) - 40

sal_normal = sal_hora * 40

sal_extra = hora * (sal_hora * 1.5)

sal_total = sal_normal + sal_extra

print(f"Você irá receber: R${sal_total:.2f}.")