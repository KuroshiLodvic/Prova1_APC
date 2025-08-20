caixa = int(input("Quanto você quer sacar? "))

nota50 = caixa // 50
caixa = caixa % 50

nota10 = caixa // 10
caixa = caixa % 10

nota5 = caixa // 5
caixa = caixa % 5

nota1 = caixa // 1

print(f"Você irá receber {nota50} nota(s) de R$50.00, {nota10} nota(s) de R$10.00, {nota5} nota(s) de R$5.00 e {nota1} nota(s) de R$1.00")