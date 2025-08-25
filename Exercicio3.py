compra = float(input("Digite o valor da sua compra: "))

if compra <= 2000:
    desconto = compra * 2/100
    print(f"Valor Total: R$ - {compra:.2f} - Desconto: R$ {desconto:.2f}")
    print(f"Valor final com desconto: R$ {compra - desconto:.2f}")
elif compra >= 2001 and compra <= 3000:
    desconto = compra * 3 / 100
    print(f"Valor Total: R$ - {compra:.2f} - Desconto: R$ {desconto:.2f}")
    print(f"Valor final com desconto: R$ {compra - desconto:.2f}")
elif compra > 3000 and compra <=5000:
    desconto = compra * 5 / 100
    print(f"Valor Total: R$ - {compra:.2f} - Desconto: R$ {desconto:.2f}")
    print(f"Valor final com desconto: R$ {compra - desconto:.2f}")
else:
    desconto = compra * 10 / 100
    print(f"Valor Total: R$ - {compra:.2f} - Desconto: R$ {desconto:.2f}")
    print(f"Valor final com desconto: R$ {compra - desconto:.2f}")