nivel = int(input("Digite o nível do Professor - informe 1 ou 2 : "))
horas = int(input("digite quantas horas o professor trabalhou : "))

n1 = 56
n2 = 66

if nivel==1:
    salbruto = horas * n1
elif nivel==2:
    salbruto = horas * n2
else:
    print("Informe um nível válido 1 ou 2")

descanso = salbruto * 0.15

salreceber = salbruto + descanso

print(f"Salário Bruto - {salbruto} - Descanso Remunerado - {descanso} - Salário à receber {salreceber}")