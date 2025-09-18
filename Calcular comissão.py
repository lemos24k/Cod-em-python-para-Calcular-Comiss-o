#2. Dado o SALÁRIO FIXO do vendedor e a VENDA MENSAL, calcular o comissão do mesmo.
#A comissão é calculada a partir da venda mensal.
#- Se ele vender mais do que 50000, ganhará 7,5% de comissão
#- Se ele vender menos ou igual a 50000 ele ganhará 5% de comissão.
#Ao final exibir o SALARIO FIXO, A VENDA, O VALOR DA COMISSÃO E O SALARIO COM A VENDA
print(f"Ola, seja bem vindo ao programa L3MO2. Fui criado para ajudar você a calcular sua comissão mensal. vamos começar?\n")
salario = float(input("Digite seu salario fixo: "))

venda = float(input("Digite sua venda mensal: "))
comissao = venda * 0.075
sal_venda = salario + (venda * 0.075)
comissao2 = venda * 0.05
sal_venda2 = salario + (venda * 0.05)
if  venda >= 50000:
    print(f"Seu salario fixo:R${salario}\nSua Venda:R${venda}\nValor da comissao :R${comissao}\nSalario fina:R${sal_venda} ")


else:
    print(f"Seu salario fixo: R${salario}\nSua Venda: R${venda}\nValor da comissão: R${comissao2}\nSalario final: R${sal_venda2} ")